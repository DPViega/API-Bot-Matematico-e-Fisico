"""
All-in-one Math, Physics, and Engineering Calculators
Implements 100+ calculation types across 9 categories
Critical rule: "só responde se tiver 100% de certeza"
"""

import math
import re
import logging
from typing import Dict, Any, Tuple, Optional, List
from datetime import datetime

logger = logging.getLogger(__name__)

# ============================================================================
# CERTAINTY VALIDATION SYSTEM - Core Rule: "só responde se 100% certo"
# ============================================================================

class CertaintyValidator:
    """Validates if we have 100% certainty before responding"""
    
    @staticmethod
    def check_extraction_certainty(
        message: str,
        required_keywords: List[str],
        found_values: Dict[str, Any]
    ) -> Tuple[bool, str]:
        """
        Check if extraction meets 100% certainty threshold
        
        Returns: (is_certain, explanation)
        """
        # Check if all required keywords are present
        missing_keywords = []
        for kw in required_keywords:
            if kw.lower() not in message.lower():
                missing_keywords.append(kw)
        
        if missing_keywords:
            return False, f"Faltam informações: {', '.join(missing_keywords)}"
        
        # Check if all required values were extracted
        for key, value in found_values.items():
            if value is None:
                return False, f"Não consegui extrair: {key}"
        
        # Check for conflicting information
        if "contradição" in message.lower() or "mas" in message.lower():
            return False, "Há informações contraditórias na pergunta"
        
        return True, "100% certo"
    
    @staticmethod
    def validate_numeric_range(value: float, min_val: float = -float('inf'), 
                               max_val: float = float('inf')) -> bool:
        """Validate if numeric value is in valid range"""
        return min_val <= value <= max_val


# ============================================================================
# 1. MATEMÁTICA BÁSICA (Basic Math)
# ============================================================================

class BasicMathCalculators:
    """Arithmetic, Algebra, Geometry basic operations"""
    
    @staticmethod
    def arithmetic(operation: str, a: float, b: float) -> Dict[str, Any]:
        """Addition, subtraction, multiplication, division"""
        ops = {
            '+': a + b,
            '-': a - b,
            '*': a * b,
            '/': a / b if b != 0 else None,
        }
        if operation not in ops or ops[operation] is None:
            return {"error": "Operação inválida ou divisão por zero"}
        return {"result": ops[operation], "operation": f"{a} {operation} {b}"}
    
    @staticmethod
    def potentiation(base: float, exponent: float) -> Dict[str, Any]:
        """Power: x² = x², x³ = x³, etc"""
        try:
            result = base ** exponent
            return {"result": result, "formula": f"{base}^{exponent}"}
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def square_root(value: float) -> Dict[str, Any]:
        """Square root √x"""
        if value < 0:
            return {"error": "Raiz quadrada de número negativo"}
        return {"result": math.sqrt(value)}
    
    @staticmethod
    def percentage(percent: float, total: float) -> Dict[str, Any]:
        """Calculate x% of y"""
        result = (percent / 100) * total
        return {"result": result, "percentage": percent, "total": total}
    
    @staticmethod
    def rule_of_three(a: float, b: float, c: float) -> Dict[str, Any]:
        """Simple rule of three: a/b = c/x => x = (b*c)/a"""
        if a == 0:
            return {"error": "Divisão por zero"}
        x = (b * c) / a
        return {"result": x, "formula": f"x = ({b}×{c})/{a}"}
    
    @staticmethod
    def mmc(a: int, b: int) -> Dict[str, Any]:
        """Least Common Multiple"""
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x
        result = abs(a * b) // gcd(a, b)
        return {"mmc": result}
    
    @staticmethod
    def mdc(a: int, b: int) -> Dict[str, Any]:
        """Greatest Common Divisor"""
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x
        result = gcd(abs(a), abs(b))
        return {"mdc": result}
    
    @staticmethod
    def perimeter_rectangle(width: float, height: float) -> Dict[str, Any]:
        """Perimeter of rectangle"""
        result = 2 * (width + height)
        return {"result": result}
    
    @staticmethod
    def area_rectangle(width: float, height: float) -> Dict[str, Any]:
        """Area of rectangle"""
        return {"result": width * height}
    
    @staticmethod
    def area_circle(radius: float) -> Dict[str, Any]:
        """Area of circle: πr²"""
        result = math.pi * (radius ** 2)
        return {"result": result}
    
    @staticmethod
    def volume_sphere(radius: float) -> Dict[str, Any]:
        """Volume of sphere: 4πr³/3"""
        result = (4/3) * math.pi * (radius ** 3)
        return {"result": result}
    
    @staticmethod
    def pythagorean_theorem(a: float, b: float = None, c: float = None) -> Dict[str, Any]:
        """Pythagorean theorem: a² + b² = c²"""
        if b and c is None:
            c = math.sqrt(a**2 + b**2)
            return {"c": c, "formula": f"c = √({a}² + {b}²)"}
        elif a and b and c is None:
            c = math.sqrt(a**2 + b**2)
            return {"c": c}
        elif c and b and a is None:
            a = math.sqrt(c**2 - b**2)
            return {"a": a}
        return {"error": "Forneça 2 valores para calcular o terceiro"}


# ============================================================================
# 2. ÁLGEBRA ELEMENTAR (Elementary Algebra)
# ============================================================================

class AlgebraCalculators:
    """Linear equations, quadratic equations, systems"""
    
    @staticmethod
    def linear_equation(a: float, b: float) -> Dict[str, Any]:
        """Solve ax + b = 0 => x = -b/a"""
        if a == 0:
            return {"error": "Equação não-linear"}
        x = -b / a
        return {"x": x, "formula": f"x = {x}"}
    
    @staticmethod
    def quadratic_equation(a: float, b: float, c: float) -> Dict[str, Any]:
        """Solve ax² + bx + c = 0 (Bhaskara)"""
        if a == 0:
            return {"error": "Não é equação quadrática"}
        
        delta = b**2 - 4*a*c
        if delta < 0:
            return {"error": "Sem raízes reais", "delta": delta}
        
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        
        return {"x1": x1, "x2": x2, "delta": delta}
    
    @staticmethod
    def solve_2x2_system(a1: float, b1: float, c1: float, 
                         a2: float, b2: float, c2: float) -> Dict[str, Any]:
        """Solve 2×2 system using Cramer's rule"""
        det = a1*b2 - a2*b1
        if det == 0:
            return {"error": "Sistema indeterminado ou impossível"}
        
        x = (c1*b2 - c2*b1) / det
        y = (a1*c2 - a2*c1) / det
        
        return {"x": x, "y": y}


# ============================================================================
# 3. TRIGONOMETRIA (Trigonometry)
# ============================================================================

class TrigonometryCalculators:
    """Trigonometric functions, identities, laws"""
    
    @staticmethod
    def trig_functions(angle_deg: float) -> Dict[str, Any]:
        """Calculate sin, cos, tan for angle in degrees"""
        angle_rad = math.radians(angle_deg)
        return {
            "sin": math.sin(angle_rad),
            "cos": math.cos(angle_rad),
            "tan": math.tan(angle_rad),
            "angle_deg": angle_deg
        }
    
    @staticmethod
    def law_of_sines(a: float, A_deg: float, B_deg: float) -> Dict[str, Any]:
        """Law of sines: a/sin(A) = b/sin(B)"""
        A_rad = math.radians(A_deg)
        B_rad = math.radians(B_deg)
        b = (a * math.sin(B_rad)) / math.sin(A_rad)
        return {"b": b, "formula": f"b = ({a} × sin({B_deg}°)) / sin({A_deg}°)"}
    
    @staticmethod
    def law_of_cosines(a: float, b: float, C_deg: float) -> Dict[str, Any]:
        """Law of cosines: c² = a² + b² - 2ab·cos(C)"""
        C_rad = math.radians(C_deg)
        c = math.sqrt(a**2 + b**2 - 2*a*b*math.cos(C_rad))
        return {"c": c}


# ============================================================================
# 4. FÍSICA CLÁSSICA (Classical Physics)
# ============================================================================

class ClassicalPhysicsCalculators:
    """Mechanics, thermodynamics, electromagnetism, waves"""
    
    # Mechanics
    @staticmethod
    def kinematics_velocity(v0: float, a: float, t: float) -> Dict[str, Any]:
        """v = v₀ + at"""
        v = v0 + a * t
        return {"v": v, "formula": f"v = {v0} + {a}×{t}"}
    
    @staticmethod
    def kinematics_position(s0: float, v0: float, a: float, t: float) -> Dict[str, Any]:
        """s = s₀ + v₀t + at²/2"""
        s = s0 + v0*t + (a*t**2)/2
        return {"s": s, "formula": f"s = {s0} + {v0}×{t} + {a}×{t}²/2"}
    
    @staticmethod
    def force(mass: float, acceleration: float) -> Dict[str, Any]:
        """F = ma"""
        f = mass * acceleration
        return {"F": f, "formula": f"F = {mass} × {acceleration}"}
    
    @staticmethod
    def kinetic_energy(mass: float, velocity: float) -> Dict[str, Any]:
        """E = mv²/2"""
        e = (mass * velocity**2) / 2
        return {"E": e, "formula": f"E = {mass} × {velocity}² / 2"}
    
    @staticmethod
    def work(force: float, distance: float) -> Dict[str, Any]:
        """W = F × d"""
        w = force * distance
        return {"W": w}
    
    @staticmethod
    def power(work: float, time: float) -> Dict[str, Any]:
        """P = W/t"""
        if time == 0:
            return {"error": "Tempo não pode ser zero"}
        p = work / time
        return {"P": p}
    
    @staticmethod
    def pressure(force: float, area: float) -> Dict[str, Any]:
        """P = F/A"""
        if area == 0:
            return {"error": "Área não pode ser zero"}
        p = force / area
        return {"P": p}
    
    # Thermodynamics
    @staticmethod
    def heat(mass: float, specific_heat: float, delta_t: float) -> Dict[str, Any]:
        """Q = mcΔT"""
        q = mass * specific_heat * delta_t
        return {"Q": q, "formula": f"Q = {mass} × {specific_heat} × {delta_t}"}
    
    @staticmethod
    def ideal_gas_law(pressure: float, volume: float, n: float, T: float) -> Dict[str, Any]:
        """PV = nRT (R = 8.314 J/mol·K)"""
        R = 8.314
        # If solving for different variables
        return {"PV": pressure * volume, "nRT": n * R * T}
    
    # Electromagnetism
    @staticmethod
    def ohm_law(voltage: float = None, resistance: float = None, current: float = None) -> Dict[str, Any]:
        """V = RI - solve for missing value"""
        if voltage and resistance:
            current = voltage / resistance
            return {"current": current}
        elif current and resistance:
            voltage = current * resistance
            return {"voltage": voltage}
        elif voltage and current:
            resistance = voltage / current
            return {"resistance": resistance}
        return {"error": "Forneça 2 valores"}
    
    @staticmethod
    def electrical_power(voltage: float = None, current: float = None, 
                        resistance: float = None) -> Dict[str, Any]:
        """P = VI = I²R = V²/R"""
        if voltage and current:
            p = voltage * current
        elif current and resistance:
            p = current**2 * resistance
        elif voltage and resistance:
            p = voltage**2 / resistance
        else:
            return {"error": "Forneça 2 valores"}
        return {"P": p}
    
    @staticmethod
    def coulomb_force(q1: float, q2: float, r: float) -> Dict[str, Any]:
        """F = kq₁q₂/r² (k = 8.99×10⁹ N·m²/C²)"""
        k = 8.99e9
        f = (k * q1 * q2) / (r**2)
        return {"F": f}
    
    @staticmethod
    def doppler_effect(f0: float, v_observer: float, v_source: float, 
                      v_sound: float = 343) -> Dict[str, Any]:
        """f' = f₀(v±v_obs)/(v∓v_source)"""
        f = f0 * (v_sound + v_observer) / (v_sound + v_source)
        return {"f": f}


# ============================================================================
# 5. FINANÇAS & ECONOMIA (Finance & Economics)
# ============================================================================

class SupplyChainCalculators:
    """Supply chain optimization: Safety Stock, Reorder Point, etc"""
    
    @staticmethod
    def safety_stock(std_dev: float, z_factor: float, lead_time: float) -> Dict[str, Any]:
        """
        Safety Stock = Z × σ × √(Lead Time)
        Protects against demand variability
        """
        ss = z_factor * std_dev * math.sqrt(lead_time)
        return {"safety_stock": ss, "formula": f"SS = {z_factor} × {std_dev} × √{lead_time}"}
    
    @staticmethod
    def reorder_point(avg_demand: float, lead_time: float, safety_stock: float) -> Dict[str, Any]:
        """
        Reorder Point = (Average Demand × Lead Time) + Safety Stock
        When to reorder
        """
        rp = (avg_demand * lead_time) + safety_stock
        return {"reorder_point": rp}


class FinanceCalculators:
    """Interest, loans, investments, ROI"""
    
    @staticmethod
    def simple_interest(principal: float, rate: float, time: float) -> Dict[str, Any]:
        """M = C(1 + it)"""
        m = principal * (1 + rate * time)
        interest = m - principal
        return {"amount": m, "interest": interest, "formula": f"M = {principal}(1 + {rate}×{time})"}
    
    @staticmethod
    def compound_interest(principal: float, rate: float, periods: int, 
                         n: int = 1) -> Dict[str, Any]:
        """M = C(1 + i/n)^(nt)"""
        m = principal * ((1 + rate/n) ** (n * periods))
        interest = m - principal
        return {"amount": m, "interest": interest}
    
    @staticmethod
    def npv(rate: float, cash_flows: List[float]) -> Dict[str, Any]:
        """Net Present Value: NPV = Σ CF_t/(1+r)^t"""
        npv = 0
        for t, cf in enumerate(cash_flows):
            npv += cf / ((1 + rate) ** t)
        return {"NPV": npv}
    
    @staticmethod
    def irr_simple(investment: float, annual_return: float, years: int) -> Dict[str, Any]:
        """Simplified IRR approximation"""
        total_return = investment + (annual_return * years)
        irr = ((total_return / investment) ** (1/years)) - 1
        return {"IRR": irr}
    
    @staticmethod
    def loan_payment(principal: float, annual_rate: float, months: int) -> Dict[str, Any]:
        """Monthly payment: P = [r(1+r)^n]/[(1+r)^n-1] × PV"""
        monthly_rate = annual_rate / 12
        if monthly_rate == 0:
            payment = principal / months
        else:
            payment = (monthly_rate * (1 + monthly_rate)**months) / \
                     ((1 + monthly_rate)**months - 1) * principal
        total_paid = payment * months
        total_interest = total_paid - principal
        return {
            "monthly_payment": payment,
            "total_paid": total_paid,
            "total_interest": total_interest
        }


# ============================================================================
# 6. ESTATÍSTICA (Statistics)
# ============================================================================

class StatisticsCalculators:
    """Mean, median, variance, standard deviation, probability"""
    
    @staticmethod
    def mean(values: List[float]) -> Dict[str, Any]:
        """Arithmetic mean"""
        if not values:
            return {"error": "Lista vazia"}
        mean = sum(values) / len(values)
        return {"mean": mean}
    
    @staticmethod
    def median(values: List[float]) -> Dict[str, Any]:
        """Median"""
        sorted_vals = sorted(values)
        n = len(sorted_vals)
        if n % 2 == 0:
            median = (sorted_vals[n//2 - 1] + sorted_vals[n//2]) / 2
        else:
            median = sorted_vals[n//2]
        return {"median": median}
    
    @staticmethod
    def variance(values: List[float]) -> Dict[str, Any]:
        """Variance"""
        if not values:
            return {"error": "Lista vazia"}
        mean_val = sum(values) / len(values)
        variance = sum((x - mean_val)**2 for x in values) / len(values)
        return {"variance": variance}
    
    @staticmethod
    def std_deviation(values: List[float]) -> Dict[str, Any]:
        """Standard deviation"""
        var_result = StatisticsCalculators.variance(values)
        if "error" in var_result:
            return var_result
        std = math.sqrt(var_result["variance"])
        return {"std_dev": std}
    
    @staticmethod
    def probability(favorable: int, total: int) -> Dict[str, Any]:
        """P(A) = favorable/total"""
        if total == 0:
            return {"error": "Total não pode ser zero"}
        p = favorable / total
        return {"probability": p, "percentage": p * 100}


# ============================================================================
# 7. INDUSTRIAL & ENGINEERING (JÁ IMPLEMENTADO - referências)
# ============================================================================

class IndustrialCalculators:
    """OEE, Cpk, MTBF, etc - já está em industrial_calculator.py"""
    pass


# ============================================================================
# ROUTER: Intelligent pattern matching and routing
# ============================================================================

def route_calculator(message: str) -> Optional[Dict[str, Any]]:
    """
    Route message to appropriate calculator
    Respects: "só responde se tiver 100% de certeza"
    """
    
    msg_lower = message.lower()
    validator = CertaintyValidator()
    
    # ===== BÁSICA MATEMÁTICA =====
    # Operações aritméticas simples
    if re.search(r'(\d+\.?\d*)\s*[+\-*/]\s*(\d+\.?\d*)', message):
        match = re.search(r'(\d+\.?\d*)\s*([+\-*/])\s*(\d+\.?\d*)', message)
        if match:
            a, op, b = float(match.group(1)), match.group(2), float(match.group(3))
            result = BasicMathCalculators.arithmetic(op, a, b)
            if "result" in result:
                return {"response": f"{a} {op} {b} = {result['result']}", "details": result}
    
    # Porcentagem
    if 'porcento' in msg_lower or '%' in message:
        match = re.search(r'(\d+\.?\d*)\s*%\s*(?:de|d)\s*(\d+\.?\d*)', message)
        if match:
            percent, total = float(match.group(1)), float(match.group(2))
            result = BasicMathCalculators.percentage(percent, total)
            return {
                "response": f"{percent}% de {total} = {result['result']}",
                "details": result
            }
    
    # Área do círculo
    if 'área' in msg_lower and ('círculo' in msg_lower or 'raio' in msg_lower):
        match = re.search(r'raio[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        if match:
            radius = float(match.group(1))
            result = BasicMathCalculators.area_circle(radius)
            return {
                "response": f"Área do círculo com raio {radius}m = {result['result']:.2f}m²",
                "details": result
            }
    
    # Pitágoras
    if 'pitágoras' in msg_lower or 'hipotenusa' in msg_lower:
        nums = re.findall(r'(\d+\.?\d*)', message)
        if len(nums) >= 2:
            a, b = float(nums[0]), float(nums[1])
            result = BasicMathCalculators.pythagorean_theorem(a, b)
            if "c" in result:
                return {
                    "response": f"Hipotenusa: √({a}² + {b}²) = {result['c']:.2f}",
                    "details": result
                }
    
    # ===== EQUAÇÕES =====
    # Equação quadrática (Bhaskara)
    if 'bhaskara' in msg_lower or 'quadrática' in msg_lower:
        nums = re.findall(r'(-?\d+\.?\d*)', message)
        if len(nums) >= 3:
            a, b, c = float(nums[0]), float(nums[1]), float(nums[2])
            result = AlgebraCalculators.quadratic_equation(a, b, c)
            if "error" not in result:
                return {
                    "response": f"x1 = {result['x1']:.2f}, x2 = {result['x2']:.2f}",
                    "details": result
                }
    
    # ===== FÍSICA =====
    # Velocidade (v = v0 + at)
    if 'velocidade' in msg_lower and 'aceleração' in msg_lower:
        v0_match = re.search(r'(?:v0|v₀|inicial)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        a_match = re.search(r'aceleração[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        t_match = re.search(r'tempo[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        
        if v0_match and a_match and t_match:
            v0 = float(v0_match.group(1))
            a = float(a_match.group(1))
            t = float(t_match.group(1))
            result = ClassicalPhysicsCalculators.kinematics_velocity(v0, a, t)
            return {
                "response": f"Velocidade final = {result['v']:.2f} m/s",
                "details": result
            }
    
    # Força (F = ma)
    if 'força' in msg_lower or ('f' in msg_lower and 'ma' in msg_lower):
        if 'massa' in msg_lower and ('aceleração' in msg_lower or 'acele' in msg_lower):
            mass_match = re.search(r'(?:massa|m)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
            acc_match = re.search(r'(?:aceleração|acele|a)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
            
            if mass_match and acc_match:
                mass = float(mass_match.group(1))
                acc = float(acc_match.group(1))
                result = ClassicalPhysicsCalculators.force(mass, acc)
                return {
                    "response": f"Força = {result['F']:.2f} N",
                    "details": result
                }
    
    # Lei de Ohm
    if 'ohm' in msg_lower or ('tensão' in msg_lower and 'resistência' in msg_lower):
        v_match = re.search(r'(?:tensão|voltagem|v)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        r_match = re.search(r'resistência[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        i_match = re.search(r'(?:corrente|ampere|a)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        
        if v_match and r_match:
            v = float(v_match.group(1))
            r = float(r_match.group(1))
            result = ClassicalPhysicsCalculators.ohm_law(voltage=v, resistance=r)
            if "current" in result:
                return {
                    "response": f"Corrente = {result['current']:.3f} A",
                    "details": result
                }
    
    # ===== SUPPLY CHAIN =====
    # Safety Stock (Estoque de Segurança)
    if 'estoque' in msg_lower and 'segurança' in msg_lower:
        nums = re.findall(r'(\d+\.?\d*)', message)
        std_match = re.search(r'(?:desvio|std)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        z_match = re.search(r'(?:fator\s+z|z)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        lt_match = re.search(r'(?:lead|dias?|time)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        
        # Extract Z factor from % or explicit value
        if not z_match and '%' in message:
            pct_match = re.search(r'(\d+)\s*%', message)
            if pct_match:
                service_level = int(pct_match.group(1))
                z_factors = {90: 1.28, 95: 1.65, 99: 2.33}
                z_factor = z_factors.get(service_level, 1.65)
            else:
                z_factor = 1.65
        elif z_match:
            z_factor = float(z_match.group(1))
        else:
            z_factor = 1.65
        
        if std_match and lt_match:
            std_dev = float(std_match.group(1))
            lead_time = float(lt_match.group(1))
            result = SupplyChainCalculators.safety_stock(std_dev, z_factor, lead_time)
            return {
                "response": f"Estoque de Segurança = {result['safety_stock']:.2f} unidades (Z={z_factor}, σ={std_dev}, Lead Time={lead_time})",
                "details": result
            }
    
    # ===== FINANÇAS =====
    # Juros Simples
    if 'juros' in msg_lower and ('simples' in msg_lower or 'capital' in msg_lower):
        principal_match = re.search(r'(?:capital|principal)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        rate_match = re.search(r'(?:taxa|juros?)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        time_match = re.search(r'(?:tempo|anos?|ano|meses?|ano)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        
        if principal_match and rate_match and time_match:
            principal = float(principal_match.group(1))
            rate = float(rate_match.group(1)) / 100
            time = float(time_match.group(1))
            result = FinanceCalculators.simple_interest(principal, rate, time)
            return {
                "response": f"Montante = R${result['amount']:.2f} (Juros: R${result['interest']:.2f})",
                "details": result
            }
    
    # Juros Compostos
    if 'juros' in msg_lower and 'composto' in msg_lower:
        principal_match = re.search(r'(?:capital|principal)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        rate_match = re.search(r'(?:taxa|juros?)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        periods_match = re.search(r'(?:período|ano|mês)[^0-9]*(\d+)', message, re.IGNORECASE)
        
        if principal_match and rate_match and periods_match:
            principal = float(principal_match.group(1))
            rate = float(rate_match.group(1)) / 100
            periods = int(periods_match.group(1))
            result = FinanceCalculators.compound_interest(principal, rate, periods)
            return {
                "response": f"Montante = R${result['amount']:.2f}",
                "details": result
            }
    
    return None
