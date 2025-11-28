"""Configuration for the AI agent"""
import logging
import re
from typing import Optional

from app.core.config import settings
from app.agents.tools import math_calculator
from app.agents.industrial_calculator import (
    calculate_oee, calculate_eoq, calculate_cpk, 
    calculate_waste, calculate_simple_linear_programming
)

logger = logging.getLogger(__name__)

# Global agent instance
_agent_instance: Optional[object] = None


class SimpleAgent:
    """Simple agent for handling chat without strands-agents dependency"""
    
    def __init__(self, name: str, model: str, system_prompt: str):
        self.name = name
        self.model = model
        self.system_prompt = system_prompt
        logger.info(f"SimpleAgent {name} initialized")
    
    def run(self, message: str) -> str:
        """
        Process a message with simple logic.
        
        If message contains math, try to solve it.
        Otherwise return a default response.
        """
        message_lower = message.lower()
        
        # Try to detect math operations
        math_keywords = ['quanto', 'calcul', 'raiz', 'elevado', 'dividido', 'multiplicado', 
                        'é', '=', '+', '-', '*', '/', 'potência', 'sqrt', 'pow', 
                        'lucro', 'receita', 'custos', 'despesa', 'investimento', 'retorno',
                        'margem', 'desconto', 'juros', 'crescimento', 'cresce', 'percentual', '%', 'vezes',
                        'oee', 'eoq', 'cpk', 'desperdício', 'defeituosa', 'programação', 'linear', 'lote', 'econômico']
        
        is_math = any(keyword in message_lower for keyword in math_keywords)
        
        if is_math:
            # Extract and evaluate mathematical expressions
            try:
                # Try to find and calculate expressions
                result = self._extract_and_calculate(message)
                if result:
                    return result
            except Exception as e:
                logger.warning(f"Error extracting math from message: {e}")
        
        # Default response for non-math queries
        return (f"Eu sou {self.name}, um assistente de IA. Para responder corretamente, "
                "preciso do Ollama rodando localmente. Por enquanto, posso apenas fazer cálculos matemáticos! "
                f"Sua pergunta foi: '{message}'")
    
    def _extract_and_calculate(self, message: str) -> Optional[str]:
        """Try to extract and calculate mathematical expressions from message"""
        # Simple extraction: look for numbers and operators
        import re
        
        # Common patterns like "10 * 5", "sqrt(144)", "2 elevado a 10"
        expressions = []
        results_text = []
        
        # Pattern: "número operador número" (suporta decimais: 1000 * 0.8)
        pattern1 = r'(\d+\.?\d*)\s*([+\-*/])\s*(\d+\.?\d*)'
        matches = re.finditer(pattern1, message)
        for match in matches:
            num1, op, num2 = match.groups()
            expr = f"{num1}{op}{num2}"
            expressions.append(expr)
        
        # Pattern: "sqrt(número)" or "sqrt número"
        pattern2 = r'sqrt\s*\(?(\d+)\)?'
        matches = re.finditer(pattern2, message, re.IGNORECASE)
        for match in matches:
            num = match.group(1)
            expr = f"sqrt({num})"
            expressions.append(expr)
        
        # Pattern: "raiz quadrada de número"
        pattern_raiz = r'raiz\s+quadrada\s+de\s+(\d+)'
        matches = re.finditer(pattern_raiz, message, re.IGNORECASE)
        for match in matches:
            num = match.group(1)
            expr = f"sqrt({num})"
            expressions.append(expr)
        
        # Pattern: "número elevado a número"
        pattern3 = r'(\d+)\s+elevado\s+a\s+(\d+)'
        matches = re.finditer(pattern3, message, re.IGNORECASE)
        for match in matches:
            base, exp = match.groups()
            expr = f"pow({base}, {exp})"
            expressions.append(expr)
        
        # Pattern: Business context - "receita X e custos Y" -> X - Y
        pattern_lucro = r'receita\s+(?:é|de)?\s+(\d+).*?custos?\s+(?:são|de)?\s+(\d+)'
        match = re.search(pattern_lucro, message, re.IGNORECASE)
        if match:
            receita, custos = match.groups()
            expr = f"{receita}-{custos}"
            expressions.append(expr)
            results_text.append(("Cálculo de lucro", f"O lucro é de {expr.replace('-', ' - ')} = "))
        
        # Pattern: "X dividido por Y pessoas"
        pattern_div = r'(\d+)\s+(?:reais?)?\s+(?:.*?)?dividid[o|a]\s+(?:entre|por)\s+(\d+)'
        match = re.search(pattern_div, message, re.IGNORECASE)
        if match:
            valor, pessoas = match.groups()
            expr = f"{valor}/{pessoas}"
            expressions.append(expr)
            results_text.append(("Divisão", f"Por pessoa: {expr} = "))
        
        # Pattern: "investimento X teve retorno Y" -> Y - X
        pattern_roi = r'investimento\s+(?:de)?\s+(\d+).*?retorno\s+(?:de)?\s+(\d+)'
        match = re.search(pattern_roi, message, re.IGNORECASE)
        if match:
            invest, retorno = match.groups()
            expr = f"{retorno}-{invest}"
            expressions.append(expr)
            results_text.append(("Lucro do investimento", f"O lucro do investimento é de {expr.replace('-', ' - ')} = "))
        
        # Pattern: "empresa cresce X vezes por ano durante Y anos" -> pow(X, Y)
        pattern_growth = r'cresce\s+(\d+\.?\d*)\s*[x×]\s+(?:por\s+)?ano\s+durante\s+(\d+)\s+anos?'
        match = re.search(pattern_growth, message, re.IGNORECASE)
        if match:
            growth_rate, years = match.groups()
            expr = f"pow({growth_rate}, {years})"
            expressions.append(expr)
            results_text.append(("Crescimento", f"A empresa cresceu "))
        
        # Pattern: "X crescimento por Y períodos/anos/meses"
        pattern_growth2 = r'(\d+\.?\d*)\s*%?\s+(?:de\s+)?crescimento\s+(?:durante|em)\s+(\d+)\s+(?:anos|meses|períodos)'
        match = re.search(pattern_growth2, message, re.IGNORECASE)
        if match:
            rate, periods = match.groups()
            # Converter percentual para multiplicador: 10% = 1.1
            multiplier = 1 + (float(rate) / 100)
            expr = f"pow({multiplier}, {periods})"
            expressions.append(expr)
            results_text.append(("Crescimento composto", f"Com crescimento de {rate}%, o valor cresceu "))
        
        # Pattern: OEE calculation
        # "Calcule OEE: Tempo Operacional = 450 min, Produção Real = 4200 peças, Ciclo Ideal = 0.1 min/peça, Peças Ruins = 120"
        pattern_oee = r'(?:calcul[ae].*?)?OEE.*?(?:tempo\s+operacional|operacional|operação)\s*[=:]?\s*(\d+\.?\d*)\s*(?:min)?.*?(?:produção\s+real|real)\s*[=:]?\s*(\d+\.?\d*)\s*(?:peças)?.*?(?:ciclo\s+ideal|ideal|taxa.*?ideal)\s*[=:]?\s*(\d+\.?\d*)\s*(?:min)?.*?(?:peças?\s+(?:ruins|defeituosas?)|defeituosas?|ruins)\s*[=:]?\s*(\d+\.?\d*)'
        match = re.search(pattern_oee, message, re.IGNORECASE | re.DOTALL)
        if match:
            op_time, prod_real, cycle_ideal, defects = match.groups()
            try:
                result = calculate_oee(
                    available_time=float(op_time),
                    planned_time=float(op_time),  # Assumindo 100% disponibilidade
                    production_real=float(prod_real),
                    production_ideal_rate=1/float(cycle_ideal),
                    defects=float(defects)
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in OEE calculation: {e}")
        
        # Pattern: EOQ/LEC calculation
        # "Calcule EOQ: Demanda Anual = 2000, Custo do Pedido = 50, Custo de Manutenção = 2"
        pattern_eoq = r'(?:calcul[ae].*?)?(?:EOQ|LEC|lote\s+econômico).*?(?:demanda\s+anual|demanda)\s*[=:]?\s*(\d+\.?\d*)\s*.*?(?:custo\s+(?:do\s+)?pedido|custo.*?pedido)\s*[=:]?\s*(\d+\.?\d*)\s*.*?(?:custo\s+(?:de\s+)?(?:manutenção|armazen[ae]gem|estoque))\s*[=:]?\s*(\d+\.?\d*)'
        match = re.search(pattern_eoq, message, re.IGNORECASE | re.DOTALL)
        if match:
            demand, order_cost, holding_cost = match.groups()
            try:
                result = calculate_eoq(
                    annual_demand=float(demand),
                    ordering_cost=float(order_cost),
                    holding_cost=float(holding_cost)
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in EOQ calculation: {e}")
        
        # Pattern: Desperdício/Waste calculation
        # "Calcule desperdício: Total Produzido = 5000, Defeituosas = 150"
        pattern_waste = r'(?:calcul[ae].*?)?(?:desperdício|waste).*?(?:total\s+produzido|produzido)\s*[=:]?\s*(\d+\.?\d*).*?(?:defeituosas?|defeitos?|ruins)\s*[=:]?\s*(\d+\.?\d*)'
        match = re.search(pattern_waste, message, re.IGNORECASE | re.DOTALL)
        if match:
            total, defects = match.groups()
            try:
                result = calculate_waste(
                    total_produced=float(total),
                    defective=float(defects)
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in waste calculation: {e}")
        
        # Pattern: Cpk calculation
        # "Calcule Cpk: LSL = 4.5, USL = 5.5, Média = 5.0, Desvio = 0.2"
        pattern_cpk = r'(?:calcul[ae].*?)?CPK.*?(?:LSL|inferior|limite.*?inferior)\s*[=:]?\s*(-?\d+\.?\d*).*?(?:USL|superior|limite.*?superior)\s*[=:]?\s*(-?\d+\.?\d*).*?(?:média|mean)\s*[=:]?\s*(-?\d+\.?\d*).*?(?:desvio|std|σ)\s*[=:]?\s*(\d+\.?\d*)'
        match = re.search(pattern_cpk, message, re.IGNORECASE | re.DOTALL)
        if match:
            lsl, usl, mean, std = match.groups()
            try:
                result = calculate_cpk(
                    lower_spec=float(lsl),
                    upper_spec=float(usl),
                    mean=float(mean),
                    std_dev=float(std)
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in Cpk calculation: {e}")
        
        # Pattern: Simple Linear Programming
        # "Otimize produção: Produto A lucro R$30, 2 horas; Produto B lucro R$50, 5 horas; Disponível 100 horas"
        pattern_lp = r'(?:otimiz[ae]|programação\s+linear).*?(?:produto\s+A|A).*?lucro\s*[=:]?\s*(\d+\.?\d*).*?(\d+\.?\d*)\s*(?:horas?).*?(?:produto\s+B|B).*?lucro\s*[=:]?\s*(\d+\.?\d*).*?(\d+\.?\d*)\s*(?:horas?).*?(?:disponível|total|horas?\s+(?:disponível|totais?))\s*[=:]?\s*(\d+\.?\d*)'
        match = re.search(pattern_lp, message, re.IGNORECASE | re.DOTALL)
        if match:
            profit_a, hours_a, profit_b, hours_b, avail_hours = match.groups()
            try:
                result = calculate_simple_linear_programming(
                    product_a_profit=float(profit_a),
                    product_a_hours=float(hours_a),
                    product_b_profit=float(profit_b),
                    product_b_hours=float(hours_b),
                    available_hours=float(avail_hours)
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in linear programming: {e}")
        
        if expressions:
            calcs = []
            for i, expr in enumerate(expressions):
                try:
                    result = math_calculator(expr)
                    
                    # Montar resposta contextualizada
                    if i < len(results_text):
                        prefix_info = results_text[i]
                        if isinstance(prefix_info, tuple):
                            context, prefix = prefix_info
                            # Adicionar contexto à resposta
                            if "cresceu" in prefix.lower():
                                calcs.append(f"{prefix}{result}x mais")
                            elif "crescimento" in prefix.lower():
                                calcs.append(f"{prefix}{result}x")
                            else:
                                calcs.append(f"{prefix}{result}")
                        else:
                            calcs.append(f"{prefix_info}{expr} = {result}")
                    else:
                        calcs.append(f"{expr} = {result}")
                        
                except Exception as e:
                    logger.error(f"Error calculating {expr}: {e}")
            
            if calcs:
                return "\n".join(calcs)
        
        return None


def initialize_agent() -> object:
    """
    Initialize and configure the AI agent.
    
    Tries to use strands-agents, falls back to SimpleAgent if not available.
    """
    global _agent_instance
    
    try:
        # Try to import and use strands-agents
        try:
            from strands_agents import Agent
            
            system_prompt = (
                f"Você é um assistente útil chamado {settings.agent_name} que pode responder perguntas gerais "
                "e realizar cálculos matemáticos. Quando receber uma pergunta que envolva cálculos, "
                "use a ferramenta de cálculo disponível. Responda sempre em português."
            )
            
            agent = Agent(
                name=settings.agent_name,
                model=settings.ollama_model,
                base_url=settings.ollama_base_url,
                system_prompt=system_prompt,
                tools=[{
                    "name": "math_calculator",
                    "description": "Ferramenta para cálculos matemáticos",
                    "function": math_calculator
                }]
            )
            
            _agent_instance = agent
            logger.info(f"Agent initialized with strands-agents")
            return agent
            
        except (ImportError, ModuleNotFoundError):
            logger.warning("strands-agents not available, using SimpleAgent fallback")
            
            system_prompt = (
                f"Você é um assistente útil chamado {settings.agent_name} que pode responder perguntas gerais "
                "e realizar cálculos matemáticos."
            )
            
            agent = SimpleAgent(
                name=settings.agent_name,
                model=settings.ollama_model,
                system_prompt=system_prompt
            )
            
            _agent_instance = agent
            return agent
            
    except Exception as e:
        logger.error(f"Failed to initialize agent: {str(e)}")
        # Create a fallback simple agent anyway
        agent = SimpleAgent(
            name=settings.agent_name,
            model=settings.ollama_model,
            system_prompt="Assistente"
        )
        _agent_instance = agent
        return agent


def get_agent() -> object:
    """
    Get the current agent instance, initializing if necessary.
    
    Returns:
        The global agent instance
    """
    global _agent_instance
    
    if _agent_instance is None:
        _agent_instance = initialize_agent()
    
    return _agent_instance


async def cleanup_agent() -> None:
    """Cleanup agent resources"""
    global _agent_instance
    
    try:
        if _agent_instance is not None:
            logger.info("Cleaning up agent resources")
            _agent_instance = None
    except Exception as e:
        logger.error(f"Error during agent cleanup: {str(e)}")
