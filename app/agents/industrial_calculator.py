"""Industrial and complex calculation tools"""
import math
import logging
from typing import Dict, Optional, List, Tuple

logger = logging.getLogger(__name__)


def calculate_oee(
    available_time: float,
    planned_time: float,
    production_real: float,
    production_ideal_rate: float,
    defects: float
) -> Dict:
    """
    Calculate OEE (Overall Equipment Effectiveness)
    OEE = Availability × Performance × Quality
    
    Args:
        available_time: Tempo operacional (minutos)
        planned_time: Tempo planejado (minutos)
        production_real: Produção real (peças)
        production_ideal_rate: Taxa ideal (peças/minuto)
        defects: Peças defeituosas
    
    Returns:
        Dict with Availability, Performance, Quality, and OEE percentage
    """
    try:
        # Availability = Time Operating / Time Planned
        availability = available_time / planned_time if planned_time > 0 else 0
        
        # Performance = (Real Production × Ideal Rate) / Operating Time
        production_ideal = production_real / production_ideal_rate if production_ideal_rate > 0 else available_time
        performance = production_real / (production_ideal_rate * available_time) if (production_ideal_rate * available_time) > 0 else 0
        
        # Quality = (Real Production - Defects) / Real Production
        quality = (production_real - defects) / production_real if production_real > 0 else 0
        
        # OEE = Availability × Performance × Quality
        oee = availability * performance * quality
        
        return {
            "availability": round(availability * 100, 2),
            "performance": round(performance * 100, 2),
            "quality": round(quality * 100, 2),
            "oee": round(oee * 100, 2),
            "details": f"Disponibilidade: {round(availability * 100, 2)}% | Performance: {round(performance * 100, 2)}% | Qualidade: {round(quality * 100, 2)}% | OEE Final: {round(oee * 100, 2)}%"
        }
    except Exception as e:
        logger.error(f"Error calculating OEE: {e}")
        return {"error": str(e)}


def calculate_eoq(
    annual_demand: float,
    ordering_cost: float,
    holding_cost: float
) -> Dict:
    """
    Calculate EOQ (Economic Order Quantity) / LEC (Lote Econômico de Compra)
    Q = √(2DS/H)
    
    Args:
        annual_demand: Demanda anual (D)
        ordering_cost: Custo por pedido (S)
        holding_cost: Custo de manutenção/armazenagem por unidade/ano (H)
    
    Returns:
        Dict with EOQ quantity and annual costs
    """
    try:
        if holding_cost <= 0:
            return {"error": "Holding cost must be greater than 0"}
        
        # Q = √(2DS/H)
        eoq = math.sqrt((2 * annual_demand * ordering_cost) / holding_cost)
        
        # Annual ordering cost
        annual_ordering_cost = (annual_demand / eoq) * ordering_cost if eoq > 0 else 0
        
        # Annual holding cost
        annual_holding_cost = (eoq / 2) * holding_cost
        
        # Total annual cost
        total_cost = annual_ordering_cost + annual_holding_cost
        
        return {
            "eoq": round(eoq, 2),
            "annual_ordering_cost": round(annual_ordering_cost, 2),
            "annual_holding_cost": round(annual_holding_cost, 2),
            "total_annual_cost": round(total_cost, 2),
            "details": f"Lote Econômico: {round(eoq, 0)} unidades | Custo Anual de Pedidos: R$ {round(annual_ordering_cost, 2)} | Custo Anual de Armazenagem: R$ {round(annual_holding_cost, 2)} | Custo Total: R$ {round(total_cost, 2)}"
        }
    except Exception as e:
        logger.error(f"Error calculating EOQ: {e}")
        return {"error": str(e)}


def calculate_cpk(
    lower_spec: float,
    upper_spec: float,
    mean: float,
    std_dev: float
) -> Dict:
    """
    Calculate Cpk (Process Capability Index)
    Cpk = min((USL - mean) / (3 × σ), (mean - LSL) / (3 × σ))
    
    Args:
        lower_spec: Limite de especificação inferior (LSL)
        upper_spec: Limite de especificação superior (USL)
        mean: Média do processo
        std_dev: Desvio padrão
    
    Returns:
        Dict with Cpk and interpretation
    """
    try:
        if std_dev <= 0:
            return {"error": "Standard deviation must be greater than 0"}
        
        # Calculate upper and lower indices
        cpu = (upper_spec - mean) / (3 * std_dev)  # Upper
        cpl = (mean - lower_spec) / (3 * std_dev)  # Lower
        
        # Cpk is the minimum
        cpk = min(cpu, cpl)
        
        # Interpretation
        if cpk < 1.0:
            interpretation = "Processo INCAPAZ - Fora das especificações"
        elif cpk < 1.33:
            interpretation = "Processo MARGINAL - Requer controle"
        elif cpk < 1.67:
            interpretation = "Processo ACEITÁVEL - Satisfatório"
        else:
            interpretation = "Processo EXCELENTE - Altamente capaz"
        
        return {
            "cpk": round(cpk, 4),
            "cpu": round(cpu, 4),
            "cpl": round(cpl, 4),
            "interpretation": interpretation,
            "details": f"Cpk: {round(cpk, 4)} | CPU: {round(cpu, 4)} | CPL: {round(cpl, 4)} | Status: {interpretation}"
        }
    except Exception as e:
        logger.error(f"Error calculating Cpk: {e}")
        return {"error": str(e)}


def calculate_mtbf_availability(
    total_time: float,
    num_failures: float,
    total_repair_time: float
) -> Dict:
    """
    Calculate MTBF (Mean Time Between Failures) and Availability
    
    Args:
        total_time: Tempo total de operação (horas)
        num_failures: Número de falhas
        total_repair_time: Tempo total de reparo (horas)
    
    Returns:
        Dict with MTBF, MTTR, and Availability
    """
    try:
        if num_failures <= 0:
            return {"error": "Número de falhas deve ser maior que 0"}
        
        # MTBF = Tempo Total / Número de Falhas
        mtbf = total_time / num_failures
        
        # MTTR = Tempo Total de Reparo / Número de Falhas
        mttr = total_repair_time / num_failures
        
        # Availability = (Tempo Total - Tempo de Reparo) / Tempo Total
        uptime = total_time - total_repair_time
        availability = (uptime / total_time) * 100 if total_time > 0 else 0
        
        return {
            "mtbf": round(mtbf, 2),
            "mttr": round(mttr, 2),
            "availability": round(availability, 2),
            "uptime": round(uptime, 2),
            "details": f"MTBF: {round(mtbf, 2)}h | MTTR: {round(mttr, 2)}h | Disponibilidade: {round(availability, 2)}%"
        }
    except Exception as e:
        logger.error(f"Error calculating MTBF/Availability: {e}")
        return {"error": str(e)}


def calculate_waste(
    total_produced: float,
    defective: float,
    rework_units: Optional[float] = None
) -> Dict:
    """
    Calculate waste percentage and losses
    
    Args:
        total_produced: Total de peças produzidas
        defective: Peças defeituosas
        rework_units: Peças que precisam retrabalho (opcional)
    
    Returns:
        Dict with waste percentage and analysis
    """
    try:
        if total_produced <= 0:
            return {"error": "Total produced must be greater than 0"}
        
        waste_percentage = (defective / total_produced) * 100
        good_pieces = total_produced - defective
        good_percentage = (good_pieces / total_produced) * 100
        
        result = {
            "total_produced": total_produced,
            "defective": defective,
            "good_pieces": good_pieces,
            "waste_percentage": round(waste_percentage, 2),
            "good_percentage": round(good_percentage, 2),
            "details": f"Total Produzido: {total_produced} | Defeituosas: {defective} | Boas: {good_pieces} | Desperdício: {round(waste_percentage, 2)}%"
        }
        
        if rework_units:
            result["rework_units"] = rework_units
            total_loss = defective - rework_units
            result["final_loss"] = total_loss
            result["rework_percentage"] = round((rework_units / defective * 100) if defective > 0 else 0, 2)
            result["details"] += f" | Retrabalho: {rework_units} unidades ({round((rework_units / defective * 100) if defective > 0 else 0, 2)}%) | Perda Final: {total_loss}"
        
        return result
    except Exception as e:
        logger.error(f"Error calculating waste: {e}")
        return {"error": str(e)}


def calculate_simple_linear_programming(
    product_a_profit: float,
    product_a_hours: float,
    product_b_profit: float,
    product_b_hours: float,
    available_hours: float
) -> Dict:
    """
    Simple linear programming: Maximize profit given machine hours constraint
    Max: 30A + 50B
    Constraint: 2A + 5B ≤ 100
    
    Args:
        product_a_profit: Lucro por unidade do produto A
        product_a_hours: Horas de máquina por unidade de A
        product_b_profit: Lucro por unidade do produto B
        product_b_hours: Horas de máquina por unidade de B
        available_hours: Horas disponíveis na máquina
    
    Returns:
        Dict with optimal production quantities and max profit
    """
    try:
        # Strategy: Analyze profit per hour for each product
        profit_per_hour_a = product_a_profit / product_a_hours if product_a_hours > 0 else 0
        profit_per_hour_b = product_b_profit / product_b_hours if product_b_hours > 0 else 0
        
        # If B is more profitable per hour, prioritize B
        if profit_per_hour_b > profit_per_hour_a:
            # Maximize B first
            max_b = available_hours / product_b_hours if product_b_hours > 0 else 0
            max_a = 0
            max_profit = max_b * product_b_profit
            strategy = f"Produzir apenas Produto B: {int(max_b)} unidades"
        else:
            # Maximize A first
            max_a = available_hours / product_a_hours if product_a_hours > 0 else 0
            max_b = 0
            max_profit = max_a * product_a_profit
            strategy = f"Produzir apenas Produto A: {int(max_a)} unidades"
        
        return {
            "product_a_quantity": round(max_a, 2),
            "product_b_quantity": round(max_b, 2),
            "max_profit": round(max_profit, 2),
            "profit_per_hour_a": round(profit_per_hour_a, 2),
            "profit_per_hour_b": round(profit_per_hour_b, 2),
            "strategy": strategy,
            "details": f"{strategy} | Lucro Máximo: R$ {round(max_profit, 2)}"
        }
    except Exception as e:
        logger.error(f"Error in linear programming: {e}")
        return {"error": str(e)}
