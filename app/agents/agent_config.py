"""Configuration for the AI agent"""
import logging
import re
from typing import Optional

from app.core.config import settings
from app.agents.tools import math_calculator
from app.agents.industrial_calculator import (
    calculate_oee, calculate_eoq, calculate_cpk, 
    calculate_waste, calculate_simple_linear_programming, calculate_mtbf_availability
)
from app.agents.advanced_calculator import (
    calculate_percentage, fraction_sum, rule_of_three, first_degree_equation,
    convert_units, circle_area, cubic_volume, pythagorean_theorem,
    trigonometric_ratio, compound_interest, simple_interest, sac_amortization,
    average, standard_deviation, combination, energy_cost, takt_time, dilution, roi_and_payback,
    weighted_average_price
)
from app.agents.all_calculators import route_calculator, CertaintyValidator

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
                        'oee', 'eoq', 'cpk', 'desperdício', 'defeituosa', 'programação', 'linear', 'lote', 'econômico',
                        'fração', 'regra', 'três', 'equação', 'conversão', 'unidade', 'área', 'volume', 'litro',
                        'hipotenusa', 'cateto', 'pitágoras', 'seno', 'cosseno', 'tangente', 'ângulo', 'grau',
                        'juros', 'composto', 'simples', 'montante', 'amortização', 'média', 'desvio', 'combinação',
                        'mtbf', 'mttr', 'disponibilidade', 'falha', 'reparo', 'confiabilidade']
        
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
        # CRITICAL RULE: "só responde se tiver 100% de certeza"
        
        # First, try the new modular calculator system
        try:
            result = route_calculator(message)
            if result and "response" in result:
                return result["response"]
        except Exception as e:
            logger.debug(f"route_calculator error: {e}")
        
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
        
        # Pattern: MTBF and Availability - com KEYWORDS
        if 'mtbf' in message.lower() or 'disponibilidade' in message.lower():
            try:
                time_match = re.search(r'(?:tempo\s+)?total[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                failures_match = re.search(r'(?:número\s+de\s+)?falhas?[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                repair_match = re.search(r'(?:tempo\s+de\s+)?reparo[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                
                if not (time_match and failures_match and repair_match):
                    nums = re.findall(r'(\d+\.?\d*)', message)
                    if len(nums) >= 3:
                        total_time, num_failures, repair_time = float(nums[0]), float(nums[1]), float(nums[2])
                else:
                    total_time = float(time_match.group(1))
                    num_failures = float(failures_match.group(1))
                    repair_time = float(repair_match.group(1))
                
                result = calculate_mtbf_availability(
                    total_time=total_time,
                    num_failures=num_failures,
                    total_repair_time=repair_time
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in MTBF calculation: {e}")
        
        # Pattern: OEE calculation - com KEYWORDS para extrair na ordem correta
        if 'oee' in message.lower():
            try:
                # Procurar por keywords para extrair cada número
                op_time_match = re.search(r'(?:tempo\s+)?(?:operacional|operação)?[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                prod_match = re.search(r'produção[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                cycle_match = re.search(r'(?:ciclo|taxa)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                defects_match = re.search(r'(?:ruins|defeito)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                
                # Se não encontrar com keywords, tenta ordem sequencial
                if not (op_time_match and prod_match and cycle_match and defects_match):
                    nums = re.findall(r'(\d+\.?\d*)', message)
                    if len(nums) >= 4:
                        op_time, prod_real, cycle_ideal, defects = float(nums[0]), float(nums[1]), float(nums[2]), float(nums[3])
                else:
                    op_time = float(op_time_match.group(1))
                    prod_real = float(prod_match.group(1))
                    cycle_ideal = float(cycle_match.group(1))
                    defects = float(defects_match.group(1))
                
                result = calculate_oee(
                    available_time=op_time,
                    planned_time=op_time,
                    production_real=prod_real,
                    production_ideal_rate=1/cycle_ideal,
                    defects=defects
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in OEE calculation: {e}")
        
        # Pattern: Takt Time FIRST (antes de EOQ) - com KEYWORDS
        if 'takt' in message.lower() or ('demanda' in message.lower() and ('peça' in message.lower() and 'turno' in message.lower())):
            try:
                demand_match = re.search(r'demanda[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                shift_match = re.search(r'turno[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                break_match = re.search(r'(?:pausa|intervalo|descanso)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                
                if not (demand_match and shift_match and break_match):
                    nums = re.findall(r'(\d+\.?\d*)', message)
                    if len(nums) >= 3:
                        demand, shift, break_min = float(nums[0]), float(nums[1]), float(nums[2])
                else:
                    demand = float(demand_match.group(1))
                    shift = float(shift_match.group(1))
                    break_min = float(break_match.group(1))
                
                result = takt_time(int(demand), int(shift), int(break_min))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in takt time: {e}")
        
        # Pattern: EOQ/LEC calculation - com KEYWORDS (APÓS Takt para não confundir)
        if re.search(r'(?:eoq|lote\s+econômico)', message, re.IGNORECASE) or ('demanda' in message.lower() and ('pedido' in message.lower() or 'manutenção' in message.lower())):
            try:
                demand_match = re.search(r'demanda[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                order_match = re.search(r'(?:custo\s+)?pedido[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                holding_match = re.search(r'(?:custo\s+)?(?:manutenção|armazenagem|estoque)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
                
                if not (demand_match and order_match and holding_match):
                    nums = re.findall(r'(\d+\.?\d*)', message)
                    if len(nums) >= 3:
                        demand, order_cost, holding_cost = float(nums[0]), float(nums[1]), float(nums[2])
                else:
                    demand = float(demand_match.group(1))
                    order_cost = float(order_match.group(1))
                    holding_cost = float(holding_match.group(1))
                
                result = calculate_eoq(
                    annual_demand=demand,
                    ordering_cost=order_cost,
                    holding_cost=holding_cost
                )
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in EOQ calculation: {e}")
        
        # Pattern: Desperdício/Waste calculation & Discos em chapa
        # "Discos diâmetro 0.5m na chapa 2x1m" ou "Total Produzido = 5000, Defeituosas = 150"
        pattern_waste_discos = r'discos?.*?diâmetro.*?(\d+\.?\d*)\s*m.*?chapa.*?(\d+)x(\d+)'
        pattern_waste = r'(?:desperdício|waste).*?(?:total\s+produzido|produzido)\s*[=:]?\s*(\d+\.?\d*).*?(?:defeituosas?|defeitos?|ruins)\s*[=:]?\s*(\d+\.?\d*)'
        
        # Try discos first
        match = re.search(pattern_waste_discos, message, re.IGNORECASE | re.DOTALL)
        if match:
            disc_diameter, width, height = match.groups()
            disc_d = float(disc_diameter)
            chapa_w, chapa_h = float(width), float(height)
            disc_radius = disc_d / 2
            disc_area = 3.14159 * (disc_radius ** 2)
            chapa_area = chapa_w * chapa_h
            num_discs = int((chapa_w / disc_d) * (chapa_h / disc_d))
            waste_area = chapa_area - (num_discs * disc_area)
            return f"Cabem {num_discs} discos de {disc_d}m de diâmetro na chapa {chapa_w}x{chapa_h}m | Área utilizada: {round(num_discs * disc_area, 2)}m² | Desperdício: {round(waste_area, 2)}m²"
        
        # Then try standard waste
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
        # "Média=10.1, Sigma=0.1, USL=10.5, LSL=9.5"
        pattern_cpk = r'média.*?(\d+\.?\d*)\D+sigma.*?(\d+\.?\d*)\D+USL.*?(\d+\.?\d*)\D+LSL.*?(\d+\.?\d*)'
        match = re.search(pattern_cpk, message, re.IGNORECASE | re.DOTALL)
        if match:
            mean, std, usl, lsl = match.groups()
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
        # "Z = 30x + 50y sujeito 2x + 5y <= 100"
        pattern_lp = r'Z.*?(\d+)x.*?(\d+)y.*?(\d+)x.*?(\d+)y.*?(\d+)'
        match = re.search(pattern_lp, message, re.IGNORECASE | re.DOTALL)
        if match:
            profit_a, profit_b, hours_a, hours_b, avail_hours = match.groups()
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
        
        # ============== NÍVEL 1: ARITMÉTICA BÁSICA ==============
        
        # Pattern: Porcentagem "15% de 8500" ou "quanto é 15 porcento de 8500"
        pattern_percent = r'(\d+\.?\d*)\s*%\s+(?:de|em)?\s*(\d+\.?\d*)'
        match = re.search(pattern_percent, message, re.IGNORECASE)
        if match:
            percent, value = match.groups()
            try:
                result = calculate_percentage(float(value), float(percent))
                return f"{percent}% de {value} = {round(result, 2)}"
            except Exception as e:
                logger.error(f"Error in percentage: {e}")
        
        # Pattern: Fração "3/4 mais 2/5" ou "3/4 + 2/5"
        pattern_frac = r'(\d+)/(\d+)\s*(?:\+|mais|e)\s*(\d+)/(\d+)'
        match = re.search(pattern_frac, message, re.IGNORECASE)
        if match:
            n1, d1, n2, d2 = match.groups()
            try:
                result = fraction_sum(float(n1), float(d1), float(n2), float(d2))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in fraction sum: {e}")
        
        # ============== NÍVEL 2: ÁLGEBRA E LÓGICA ==============
        
        # Pattern: Regra de Três "Se 3 máquinas fazem 100 peças, quantas 5 máquinas fazem"
        pattern_rule3 = r'(\d+)\s+máquinas?[^0-9]*(\d+)\s+peças?[^0-9]*(\d+)\s+máquinas?'
        match = re.search(pattern_rule3, message, re.IGNORECASE)
        if match:
            a, b, c = match.groups()
            try:
                result = rule_of_three(float(a), float(b), float(c))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in rule of three: {e}")
        
        # Pattern: Equação de 1º grau "3x + 10 = 25" ou "descubra x: 3x + 10 = 25"
        pattern_eq1 = r'(\d+\.?\d*)\s*x\s*\+\s*(\d+\.?\d*)\s*=\s*(\d+\.?\d*)'
        match = re.search(pattern_eq1, message)
        if match:
            a, b, c = match.groups()
            try:
                result = first_degree_equation(float(a), float(b), float(c))
                if "error" not in result:
                    return f"Equação {a}x + {b} = {c}: x = {result['x']}"
            except Exception as e:
                logger.error(f"Error in equation: {e}")
        
        # Pattern: Conversão de unidades "0.45 km em mm" ou "0.45 quilômetros para milímetros"
        pattern_conv = r'(\d+\.?\d*)\s*(km|quilômetro|quilômetros|m|metro|metros|cm|centímetro|centímetros|mm|milímetro|milímetros).*?(?:para|em)\s*(km|quilômetro|quilômetros|m|metro|metros|cm|centímetro|centímetros|mm|milímetro|milímetros)'
        match = re.search(pattern_conv, message, re.IGNORECASE)
        if match:
            value, from_u, to_u = match.groups()
            # Mapear nomes de unidades para abreviações
            unit_map = {'quilômetro': 'km', 'quilômetros': 'km', 'metro': 'm', 'metros': 'm', 'centímetro': 'cm', 'centímetros': 'cm', 'milímetro': 'mm', 'milímetros': 'mm'}
            from_u_short = unit_map.get(from_u.lower(), from_u.lower()[:2] if len(from_u) >= 2 else from_u.lower())
            to_u_short = unit_map.get(to_u.lower(), to_u.lower()[:2] if len(to_u) >= 2 else to_u.lower())
            try:
                result = convert_units(float(value), from_u_short, to_u_short)
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in unit conversion: {e}")
        
        # ============== NÍVEL 3: GEOMETRIA E TRIGONOMETRIA ==============
        
        # Pattern: Área de círculo "área de um círculo com raio de 5 metros"
        pattern_circle = r'(?:área|area).*?círculo.*?raio\s+(?:de)?\s*(\d+\.?\d*)'
        match = re.search(pattern_circle, message, re.IGNORECASE)
        if match:
            radius = match.group(1)
            try:
                result = circle_area(float(radius))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in circle area: {e}")
        
        # Pattern: Volume cúbico "tanque cúbico de 2 metros" ou "quantos litros em cubo 2m"
        pattern_volume = r'(?:volume|quantos?\s+litros).*?(?:cubo|cúbico|lado)\s+(?:de)?\s*(\d+\.?\d*)'
        match = re.search(pattern_volume, message, re.IGNORECASE)
        if match:
            side = match.group(1)
            try:
                result = cubic_volume(float(side))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in cubic volume: {e}")
        
        # Pattern: Teorema de Pitágoras "catetos 3 e 4, hipotenusa?"
        pattern_pythag = r'catetos?\s+(?:de\s+)?(\d+\.?\d*).*?(?:\s+e\s+|\s+)(\d+\.?\d*)'
        match = re.search(pattern_pythag, message, re.IGNORECASE)
        if match:
            a, b = match.groups()
            try:
                result = pythagorean_theorem(float(a), float(b))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in Pythagorean theorem: {e}")
        
        # Pattern: Trigonometria "seno/cosseno/tangente de 30 graus"
        pattern_trig = r'(?:seno|cosseno|tangente|sen|cos|tan)\s+(?:de)?\s*(\d+\.?\d*)\s*(?:graus?|°)?'
        match = re.search(pattern_trig, message, re.IGNORECASE)
        if match:
            angle = match.group(1)
            trig_type = "sin" if "sen" in message.lower() else ("cos" if "cos" in message.lower() else "tan")
            try:
                result = trigonometric_ratio(float(angle), trig_type)
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in trigonometry: {e}")
        
        # ============== NÍVEL 4: MATEMÁTICA FINANCEIRA ==============
        
        # Pattern: Juros Compostos "R$ 1000 a 2% ao mês por 12 meses"
        pattern_compound = r'R\$\s*(\d+\.?\d*)\s*(?:reais?)?.*?(\d+\.?\d*)\s*%.*?(\d+)\s*(?:meses?|months?)'
        match = re.search(pattern_compound, message, re.IGNORECASE)
        if match:
            principal, rate, months = match.groups()
            try:
                result = compound_interest(float(principal), float(rate), int(months))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in compound interest: {e}")
        
        # Pattern: Juros Simples "R$ 1000 a 2% ao mês por 12 meses juros simples"
        pattern_simple = r'(?:juros?\s+simples?).*?(\d+\.?\d*)\s*(?:reais?|R\$)?.*?(\d+\.?\d*)\s*%.*?(\d+)\s*(?:meses?|months?)'
        match = re.search(pattern_simple, message, re.IGNORECASE)
        if match:
            principal, rate, months = match.groups()
            try:
                result = simple_interest(float(principal), float(rate), int(months))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in simple interest: {e}")
        
        # Pattern: SAC "empréstimo 10000 a 12% em 10 meses SAC"
        pattern_sac = r'(?:SAC|amortização).*?(\d+\.?\d*)\s*(?:reais?|R\$)?.*?(\d+\.?\d*)\s*%.*?(\d+)\s*(?:meses?|months?)'
        match = re.search(pattern_sac, message, re.IGNORECASE)
        if match:
            loan, rate, months = match.groups()
            try:
                result = sac_amortization(float(loan), float(rate), int(months))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in SAC: {e}")
        
        # ============== NÍVEL 5: ESTATÍSTICA ==============
        
        # Pattern: Média "média de 10, 20, 30, 40"
        pattern_avg = r'(?:média|media|average).*?(\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)+)'
        match = re.search(pattern_avg, message, re.IGNORECASE)
        if match:
            values_str = match.group(1)
            try:
                values = [float(x.strip()) for x in values_str.split(',')]
                result = average(values)
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in average: {e}")
        
        # Pattern: Combinação "C(10, 3)" ou "combinação de 10 em 3"
        pattern_comb = r'(?:combinação|C)\s*\(?(\d+)\s*,?\s*(\d+)\)?'
        match = re.search(pattern_comb, message, re.IGNORECASE)
        if match:
            n, k = match.groups()
            try:
                result = combination(int(n), int(k))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in combination: {e}")
        
        # Pattern: Energia - flexível para qualquer ordem
        if re.search(r'(?:motor|energia|kw)', message, re.IGNORECASE):
            nums = re.findall(r'(\d+\.?\d*)', message)
            rate_str = re.search(r'R\$\s*([\d,\.]+)', message)
            if len(nums) >= 3 and rate_str:
                try:
                    power, hours_day, num_days = float(nums[0]), float(nums[1]), float(nums[2])
                    rate = float(rate_str.group(1).replace(',', '.'))
                    result = energy_cost(power, hours_day, int(num_days), rate)
                    if "error" not in result:
                        return result["details"]
                except Exception as e:
                    logger.error(f"Error in energy cost: {e}")
        
        
        # Pattern: Diluição "100L a 50%, diluir para 20%"
        pattern_dilut = r'(\d+\.?\d*)\s*[L|l].*?(\d+\.?\d*)\s*%.*?(\d+\.?\d*)\s*%'
        match = re.search(pattern_dilut, message, re.IGNORECASE)
        if match:
            volume, conc1, conc2 = match.groups()
            try:
                result = dilution(float(volume), float(conc1), float(conc2))
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in dilution: {e}")
        
        # Pattern: ROI e Payback "Robô 200k, economiza 15k/mês, calcule payback e ROI em 24 meses"
        pattern_roi = r'(?:robô|investimento|custo).*?(\d+)\s*k?.*?(?:economiza?|poupança?).*?(\d+)\s*k?.*?(?:meses?|payback).*?(\d+)?'
        match = re.search(pattern_roi, message, re.IGNORECASE)
        if match:
            groups = match.groups()
            investment = float(groups[0]) * (1000 if 'k' in message[max(0, message.find(groups[0])-5):message.find(groups[0])+5].lower() else 1)
            monthly = float(groups[1]) * (1000 if 'k' in message[max(0, message.find(groups[1])-5):message.find(groups[1])+5].lower() else 1)
            months = int(float(groups[2])) if len(groups) > 2 and groups[2] else 24
            try:
                result = roi_and_payback(investment, monthly, months)
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in ROI/Payback: {e}")
        
        # Pattern: Preço médio ponderado "Lote 1: 500 unidades a R$ 10,00. Lote 2: 300 unidades a R$ 15,00"
        pattern_wavg = r'Lote.*?(\d+)\s*unidades?.*?R\$\s*([\d,\.]+)'
        matches = re.findall(pattern_wavg, message, re.IGNORECASE)
        if matches and len(matches) > 0:
            try:
                items = []
                for qty_str, price_str in matches:
                    qty = float(qty_str)
                    price = float(price_str.replace(',', '.').rstrip('.'))
                    items.append((qty, price))
                result = weighted_average_price(items)
                if "error" not in result:
                    return result["details"]
            except Exception as e:
                logger.error(f"Error in weighted average price: {e}")
        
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
