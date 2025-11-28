"""Advanced calculators for different mathematical domains"""
import math
import logging
from typing import Dict, Optional, Tuple
from fractions import Fraction

logger = logging.getLogger(__name__)


# ============== NÍVEL 1: ARITMÉTICA BÁSICA ==============

def calculate_percentage(value: float, percentage: float) -> float:
    """Calcule porcentagem: X% de Y"""
    return (percentage / 100) * value


def calculate_fraction_to_decimal(numerator: float, denominator: float) -> float:
    """Converte fração para decimal: numerador/denominador"""
    if denominator == 0:
        raise ValueError("Denominador não pode ser zero")
    return numerator / denominator


def fraction_sum(f1_num: float, f1_den: float, f2_num: float, f2_den: float) -> Dict:
    """Soma de frações: (a/b) + (c/d)"""
    try:
        f1 = Fraction(int(f1_num), int(f1_den))
        f2 = Fraction(int(f2_num), int(f2_den))
        result = f1 + f2
        return {
            "fraction": f"{result.numerator}/{result.denominator}",
            "decimal": round(float(result), 10),
            "details": f"{f1_num}/{f1_den} + {f2_num}/{f2_den} = {result.numerator}/{result.denominator} = {round(float(result), 10)}"
        }
    except Exception as e:
        logger.error(f"Error in fraction sum: {e}")
        return {"error": str(e)}


# ============== NÍVEL 2: ÁLGEBRA E LÓGICA ==============

def rule_of_three(a: float, b: float, c: float) -> Dict:
    """Regra de Três: Se A está para B, C está para X"""
    try:
        x = (c * b) / a
        return {
            "x": round(x, 10),
            "details": f"Se {a} está para {b}, então {c} está para {round(x, 2)}"
        }
    except Exception as e:
        logger.error(f"Error in rule of three: {e}")
        return {"error": str(e)}


def first_degree_equation(a: float, b: float, c: float) -> Dict:
    """Resolva equação de 1º grau: ax + b = c => x = (c - b) / a"""
    try:
        if a == 0:
            return {"error": "Coeficiente 'a' não pode ser zero"}
        x = (c - b) / a
        return {
            "x": round(x, 10),
            "details": f"Para {a}x + {b} = {c}, x = {round(x, 10)}"
        }
    except Exception as e:
        logger.error(f"Error in first degree equation: {e}")
        return {"error": str(e)}


def convert_units(value: float, from_unit: str, to_unit: str) -> Dict:
    """Converte entre unidades comuns de comprimento"""
    conversions = {
        ("mm", "cm"): 0.1,
        ("cm", "mm"): 10,
        ("cm", "m"): 0.01,
        ("m", "cm"): 100,
        ("m", "km"): 0.001,
        ("km", "m"): 1000,
        ("km", "mm"): 1_000_000,
        ("mm", "km"): 0.000_001,
    }
    
    key = (from_unit.lower(), to_unit.lower())
    if key in conversions:
        result = value * conversions[key]
        return {
            "result": round(result, 10),
            "details": f"{value} {from_unit} = {round(result, 2)} {to_unit}"
        }
    return {"error": f"Conversão de {from_unit} para {to_unit} não suportada"}


# ============== NÍVEL 3: GEOMETRIA E TRIGONOMETRIA ==============

def circle_area(radius: float) -> Dict:
    """Área de um círculo: π × r²"""
    try:
        area = math.pi * (radius ** 2)
        return {
            "area": round(area, 10),
            "details": f"Círculo com raio {radius}m: Área = π × {radius}² = {round(area, 2)} m²"
        }
    except Exception as e:
        logger.error(f"Error in circle area: {e}")
        return {"error": str(e)}


def cubic_volume(side: float) -> Dict:
    """Volume de um cubo: lado³ ou Litros"""
    try:
        volume_m3 = side ** 3
        volume_liters = volume_m3 * 1000
        return {
            "volume_m3": round(volume_m3, 10),
            "volume_liters": round(volume_liters, 2),
            "details": f"Cubo de {side}m: Volume = {round(volume_m3, 2)} m³ = {round(volume_liters, 0)} litros"
        }
    except Exception as e:
        logger.error(f"Error in cubic volume: {e}")
        return {"error": str(e)}


def pythagorean_theorem(side_a: float, side_b: float) -> Dict:
    """Teorema de Pitágoras: c² = a² + b²"""
    try:
        c = math.sqrt((side_a ** 2) + (side_b ** 2))
        return {
            "hypotenuse": round(c, 10),
            "details": f"Catetos {side_a}m e {side_b}m: Hipotenusa = √({side_a}² + {side_b}²) = {round(c, 2)}m"
        }
    except Exception as e:
        logger.error(f"Error in Pythagorean theorem: {e}")
        return {"error": str(e)}


def trigonometric_ratio(angle_degrees: float, ratio_type: str) -> Dict:
    """Calcule seno, cosseno ou tangente"""
    try:
        angle_rad = math.radians(angle_degrees)
        
        if ratio_type.lower() == "sin":
            result = math.sin(angle_rad)
            func = "seno"
        elif ratio_type.lower() == "cos":
            result = math.cos(angle_rad)
            func = "cosseno"
        elif ratio_type.lower() == "tan":
            result = math.tan(angle_rad)
            func = "tangente"
        else:
            return {"error": f"Tipo '{ratio_type}' não reconhecido. Use: sin, cos ou tan"}
        
        return {
            "result": round(result, 10),
            "details": f"{func.capitalize()} de {angle_degrees}° = {round(result, 10)}"
        }
    except Exception as e:
        logger.error(f"Error in trigonometric ratio: {e}")
        return {"error": str(e)}


# ============== NÍVEL 4: MATEMÁTICA FINANCEIRA ==============

def compound_interest(principal: float, rate_percent: float, months: int) -> Dict:
    """Juros Compostos: M = P × (1 + i)^n"""
    try:
        rate = rate_percent / 100
        amount = principal * ((1 + rate) ** months)
        interest = amount - principal
        
        return {
            "amount": round(amount, 2),
            "interest": round(interest, 2),
            "details": f"Principal R$ {principal:.2f} a {rate_percent}% a.m. por {months} meses: Montante = R$ {round(amount, 2)} | Juros = R$ {round(interest, 2)}"
        }
    except Exception as e:
        logger.error(f"Error in compound interest: {e}")
        return {"error": str(e)}


def simple_interest(principal: float, rate_percent: float, months: int) -> Dict:
    """Juros Simples: J = P × i × n"""
    try:
        rate = rate_percent / 100
        interest = principal * rate * months
        amount = principal + interest
        
        return {
            "amount": round(amount, 2),
            "interest": round(interest, 2),
            "details": f"Principal R$ {principal:.2f} a {rate_percent}% a.m. por {months} meses: Juros = R$ {round(interest, 2)} | Montante = R$ {round(amount, 2)}"
        }
    except Exception as e:
        logger.error(f"Error in simple interest: {e}")
        return {"error": str(e)}


def sac_amortization(loan_amount: float, annual_rate: float, num_months: int) -> Dict:
    """Sistema de Amortização Constante (SAC) - Primeira parcela"""
    try:
        monthly_rate = annual_rate / 100 / 12
        constant_amortization = loan_amount / num_months
        first_month_interest = loan_amount * monthly_rate
        first_payment = constant_amortization + first_month_interest
        
        return {
            "first_payment": round(first_payment, 2),
            "amortization": round(constant_amortization, 2),
            "interest": round(first_month_interest, 2),
            "details": f"Empréstimo R$ {loan_amount:.2f} em {num_months} meses a {annual_rate}%: 1ª Parcela = R$ {round(first_payment, 2)} (Amortização: R$ {round(constant_amortization, 2)} + Juros: R$ {round(first_month_interest, 2)})"
        }
    except Exception as e:
        logger.error(f"Error in SAC amortization: {e}")
        return {"error": str(e)}


# ============== NÍVEL 5: ESTATÍSTICA E PROBABILIDADE ==============

def average(values: list) -> Dict:
    """Média aritmética"""
    try:
        if not values:
            return {"error": "Lista vazia"}
        avg = sum(values) / len(values)
        return {
            "average": round(avg, 10),
            "details": f"Média de {len(values)} valores: {round(avg, 2)}"
        }
    except Exception as e:
        logger.error(f"Error in average: {e}")
        return {"error": str(e)}


def standard_deviation(values: list) -> Dict:
    """Desvio padrão (amostra)"""
    try:
        if len(values) < 2:
            return {"error": "Precisa de pelo menos 2 valores"}
        
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
        std_dev = math.sqrt(variance)
        
        return {
            "std_dev": round(std_dev, 10),
            "details": f"Desvio padrão de {len(values)} valores: {round(std_dev, 2)}"
        }
    except Exception as e:
        logger.error(f"Error in standard deviation: {e}")
        return {"error": str(e)}


def combination(n: int, k: int) -> Dict:
    """Combinação: C(n,k) = n! / (k! × (n-k)!)"""
    try:
        if k > n or k < 0:
            return {"error": "k não pode ser maior que n"}
        result = math.comb(n, k)
        return {
            "combination": result,
            "details": f"Combinação C({n},{k}) = {result}"
        }
    except Exception as e:
        logger.error(f"Error in combination: {e}")
        return {"error": str(e)}
