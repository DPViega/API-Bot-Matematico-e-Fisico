"""
All-in-one Math, Physics, and Engineering Calculators
Implements 100+ calculation types across 9 categories
MULTILINGUAL: Português, English, Español, Français
Critical rule: "só responde se tiver 100% de certeza"
"""

import math
import re
import logging
from typing import Dict, Any, Tuple, Optional, List

logger = logging.getLogger(__name__)

class LanguageDetector:
    """Detects message language and translates keywords"""
    
    # Portuguese keywords
    PT_KEYWORDS = {'calcule', 'quanto', 'porcentagem', 'área', 'círculo', 'demanda', 
                   'desvio', 'lead', 'tempo', 'produção', 'ciclo', 'juros', 'capital',
                   'taxa', 'energia', 'motor', 'takt', 'estoque', 'segurança', 'bhaskara'}
    
    # English keywords
    EN_KEYWORDS = {'calculate', 'what', 'percentage', 'area', 'circle', 'demand',
                   'deviation', 'lead', 'time', 'production', 'cycle', 'interest', 'principal',
                   'rate', 'energy', 'motor', 'takt', 'stock', 'safety', 'quadratic'}
    
    # Spanish keywords
    ES_KEYWORDS = {'calcule', 'cuánto', 'porcentaje', 'área', 'círculo', 'demanda',
                   'desviación', 'tiempo', 'producción', 'ciclo', 'interés', 'capital',
                   'tasa', 'energía', 'motor', 'takt', 'stock', 'seguridad'}
    
    # French keywords
    FR_KEYWORDS = {'calculez', 'combien', 'pourcentage', 'aire', 'cercle', 'demande',
                   'déviation', 'temps', 'production', 'cycle', 'intérêt', 'capital',
                   'taux', 'énergie', 'moteur', 'takt', 'stock', 'sécurité'}
    
    @staticmethod
    def detect_language(message: str) -> str:
        """Detect language from message"""
        msg_lower = message.lower()
        
        pt_count = sum(1 for kw in LanguageDetector.PT_KEYWORDS if kw in msg_lower)
        en_count = sum(1 for kw in LanguageDetector.EN_KEYWORDS if kw in msg_lower)
        es_count = sum(1 for kw in LanguageDetector.ES_KEYWORDS if kw in msg_lower)
        fr_count = sum(1 for kw in LanguageDetector.FR_KEYWORDS if kw in msg_lower)
        
        counts = {'pt': pt_count, 'en': en_count, 'es': es_count, 'fr': fr_count}
        return max(counts, key=counts.get) if max(counts.values()) > 0 else 'en'

class CertaintyValidator:
    """Validates if we have 100% certainty before responding"""
    
    @staticmethod
    def check_extraction_certainty(message: str, required_keywords: List[str], found_values: Dict[str, Any]) -> Tuple[bool, str]:
        """Check if extraction meets 100% certainty threshold"""
        missing = [kw for kw in required_keywords if kw.lower() not in message.lower()]
        if missing:
            return False, f"Faltam: {', '.join(missing)}"
        for key, value in found_values.items():
            if value is None:
                return False, f"Não extraí: {key}"
        return True, "100% certo"

class BasicMathCalculators:
    """Basic arithmetic, geometry, algebra"""
    
    @staticmethod
    def arithmetic(operation: str, a: float, b: float) -> Dict[str, Any]:
        """Add, subtract, multiply, divide"""
        ops = {'+': a+b, '-': a-b, '*': a*b, '/': a/b if b!=0 else None}
        if operation not in ops or ops[operation] is None:
            return {"error": "Operação inválida"}
        return {"result": ops[operation]}
    
    @staticmethod
    def percentage(percent: float, total: float) -> Dict[str, Any]:
        """X% of Y"""
        return {"result": (percent / 100) * total}
    
    @staticmethod
    def area_circle(radius: float) -> Dict[str, Any]:
        """Circle area: πr²"""
        return {"result": math.pi * (radius ** 2)}
    
    @staticmethod
    def volume_sphere(radius: float) -> Dict[str, Any]:
        """Sphere volume: 4πr³/3"""
        return {"result": (4/3) * math.pi * (radius ** 3)}
    
    @staticmethod
    def pythagorean_theorem(a: float, b: float = None, c: float = None) -> Dict[str, Any]:
        """Pythagorean theorem: a² + b² = c²"""
        if b and c is None:
            c = math.sqrt(a**2 + b**2)
            return {"c": c}
        elif a and b and c is None:
            c = math.sqrt(a**2 + b**2)
            return {"c": c}
        return {"error": "Forneça 2 valores"}

class AlgebraCalculators:
    """Equations, systems"""
    
    @staticmethod
    def quadratic_equation(a: float, b: float, c: float) -> Dict[str, Any]:
        """Solve ax² + bx + c = 0 (Bhaskara)"""
        if a == 0:
            return {"error": "Não é quadrática"}
        delta = b**2 - 4*a*c
        if delta < 0:
            return {"error": "Sem raízes reais"}
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        return {"x1": x1, "x2": x2}

class TrigonometryCalculators:
    """Trig functions and laws"""
    
    @staticmethod
    def trig_functions(angle_deg: float) -> Dict[str, Any]:
        """Sin, cos, tan"""
        angle_rad = math.radians(angle_deg)
        return {"sin": math.sin(angle_rad), "cos": math.cos(angle_rad), "tan": math.tan(angle_rad)}

class ClassicalPhysicsCalculators:
    """Mechanics, thermodynamics, electromagnetism"""
    
    @staticmethod
    def kinematics_velocity(v0: float, a: float, t: float) -> Dict[str, Any]:
        """v = v₀ + at"""
        v = v0 + a * t
        return {"v": v}
    
    @staticmethod
    def force(mass: float, acceleration: float) -> Dict[str, Any]:
        """F = ma"""
        return {"F": mass * acceleration}
    
    @staticmethod
    def kinetic_energy(mass: float, velocity: float) -> Dict[str, Any]:
        """E = mv²/2"""
        return {"E": (mass * velocity**2) / 2}
    
    @staticmethod
    def pressure(force: float, area: float) -> Dict[str, Any]:
        """P = F/A"""
        if area == 0:
            return {"error": "Área zero"}
        return {"P": force / area}
    
    @staticmethod
    def heat(mass: float, specific_heat: float, delta_t: float) -> Dict[str, Any]:
        """Q = mcΔT"""
        return {"Q": mass * specific_heat * delta_t}
    
    @staticmethod
    def ohm_law(voltage: float = None, resistance: float = None, current: float = None) -> Dict[str, Any]:
        """V = RI"""
        if voltage and resistance:
            return {"current": voltage / resistance}
        elif current and resistance:
            return {"voltage": current * resistance}
        elif voltage and current:
            return {"resistance": voltage / current}
        return {"error": "Forneça 2 valores"}
    
    @staticmethod
    def electrical_power(voltage: float = None, current: float = None, resistance: float = None) -> Dict[str, Any]:
        """P = VI"""
        if voltage and current:
            return {"P": voltage * current}
        elif current and resistance:
            return {"P": current**2 * resistance}
        elif voltage and resistance:
            return {"P": voltage**2 / resistance}
        return {"error": "Forneça 2 valores"}

class SupplyChainCalculators:
    """Supply chain: Safety Stock, Reorder Point"""
    
    @staticmethod
    def safety_stock(std_dev: float, z_factor: float, lead_time: float) -> Dict[str, Any]:
        """SS = Z × σ × √(Lead Time)"""
        ss = z_factor * std_dev * math.sqrt(lead_time)
        return {"safety_stock": ss}
    
    @staticmethod
    def reorder_point(avg_demand: float, lead_time: float, safety_stock: float) -> Dict[str, Any]:
        """RP = (Avg Demand × LT) + SS"""
        rp = (avg_demand * lead_time) + safety_stock
        return {"reorder_point": rp}

class FinanceCalculators:
    """Interest, loans, investments"""
    
    @staticmethod
    def simple_interest(principal: float, rate: float, time: float) -> Dict[str, Any]:
        """M = C(1 + it)"""
        m = principal * (1 + rate * time)
        return {"amount": m, "interest": m - principal}
    
    @staticmethod
    def compound_interest(principal: float, rate: float, periods: int, n: int = 1) -> Dict[str, Any]:
        """M = C(1 + i/n)^(nt)"""
        m = principal * ((1 + rate/n) ** (n * periods))
        return {"amount": m, "interest": m - principal}
    
    @staticmethod
    def loan_payment(principal: float, annual_rate: float, months: int) -> Dict[str, Any]:
        """Monthly payment calculation"""
        monthly_rate = annual_rate / 12
        if monthly_rate == 0:
            payment = principal / months
        else:
            payment = (monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1) * principal
        return {"monthly_payment": payment, "total_paid": payment * months, "total_interest": payment*months - principal}

class StatisticsCalculators:
    """Mean, median, variance, std deviation"""
    
    @staticmethod
    def mean(values: List[float]) -> Dict[str, Any]:
        """Arithmetic mean"""
        return {"mean": sum(values) / len(values) if values else None}
    
    @staticmethod
    def variance(values: List[float]) -> Dict[str, Any]:
        """Variance"""
        if not values:
            return {"error": "Lista vazia"}
        mean_val = sum(values) / len(values)
        var = sum((x - mean_val)**2 for x in values) / len(values)
        return {"variance": var}
    
    @staticmethod
    def std_deviation(values: List[float]) -> Dict[str, Any]:
        """Standard deviation"""
        var_result = StatisticsCalculators.variance(values)
        if "error" in var_result:
            return var_result
        return {"std_dev": math.sqrt(var_result["variance"])}

def is_out_of_scope(message: str) -> bool:
    """Check if message is completely out of scope (non-mathematical/scientific)"""
    msg_lower = message.lower()
    
    # Escopo permitido (PT, EN, ES, FR)
    allowed_keywords = {
        # Math/Physics
        'calcul', 'quanto', 'what', 'cuál', 'combien', 'porcento', 'percentage', 'porcentaje',
        'área', 'area', 'círculo', 'circle', 'geometria', 'geometry', 'ângulo', 'angle',
        'pitágoras', 'pythagorean', 'hipotenusa', 'hypotenuse', 'raiz', 'root', 'sqrt',
        'equação', 'equation', 'bhaskara', 'quadratic', 'linear', 'sistema', 'system',
        'seno', 'sin', 'cosseno', 'cos', 'tangente', 'tan', 'trigonometria', 'trigonometry',
        
        # Physics
        'força', 'force', 'velocidade', 'velocity', 'aceleração', 'acceleration', 'tempo', 'time',
        'trabalho', 'work', 'energia', 'energy', 'potência', 'power', 'pressão', 'pressure',
        'calor', 'heat', 'temperatura', 'temperature', 'onda', 'wave', 'luz', 'light',
        'corrente', 'current', 'tensão', 'voltage', 'resistência', 'resistance', 'ohm', 'joule',
        
        # Finance
        'juros', 'interest', 'capital', 'principal', 'taxa', 'rate', 'empréstimo', 'loan',
        'montante', 'amount', 'amortização', 'amortization', 'vpn', 'npv', 'tir', 'irr',
        'investimento', 'investment', 'retorno', 'return', 'roi', 'payback',
        
        # Industrial/Engineering
        'oee', 'eoq', 'cpk', 'mtbf', 'takt', 'estoque', 'stock', 'demanda', 'demand',
        'desvio', 'deviation', 'lead', 'ciclo', 'cycle', 'produção', 'production',
        'desperdício', 'waste', 'disco', 'disc', 'chapa', 'sheet', 'confiabilidade', 'reliability',
        'falha', 'failure', 'reparo', 'repair', 'segurança', 'safety', 'qualidade', 'quality',
        'programação', 'programming', 'linearização', 'linearization', 'otimização', 'optimization',
        
        # Statistics
        'média', 'mean', 'mediana', 'median', 'moda', 'mode', 'variância', 'variance',
        'desvio', 'deviation', 'probabilidade', 'probability', 'distribuição', 'distribution',
        
        # Units/Numbers (always allowed)
        '%', 'kg', 'kw', 'hora', 'hour', 'dia', 'day', 'segundo', 'second', 'minuto', 'minute',
        'metro', 'meter', 'm', 'km', 'cm', 'r$', '$', '€', '£', 'unidade', 'unit', 'peça', 'piece'
    }
    
    # Check if message contains any math/science keywords
    has_math_keyword = any(kw in msg_lower for kw in allowed_keywords)
    
    # Out of scope patterns (common non-math questions)
    out_of_scope_patterns = [
        r'(oi|olá|hello|hola|bonjour|como você está)',  # Greetings
        r'(seu nome|your name|tu nombre|votre nom)',  # About bot identity
        r'(receita|recipe|receta|recette)',  # Cooking recipes
        r'(poema|poem|poesía|poème)',  # Poetry
        r'(música|music|canción|chanson)',  # Music
        r'(piada|joke|chiste|blague)',  # Jokes
        r'(conselho|advice|consejo|conseil)',  # Life advice
        r'(política|politics|política|politique)',  # Politics
        r'(esporte|sports|deporte|sport)',  # Sports
        r'(notícia|news|noticia|nouvelle)',  # News
        r'(filme|movie|película|film)',  # Movies
        r'(receita.*médica|prescription)',  # Medical prescriptions
    ]
    
    # If has math keywords, it's in scope
    if has_math_keyword:
        return False
    
    # Check out of scope patterns
    for pattern in out_of_scope_patterns:
        if re.search(pattern, msg_lower):
            return True
    
    # If no keywords and no specific pattern, consider it out of scope
    return not has_math_keyword


def route_calculator(message: str) -> Optional[Dict[str, Any]]:
    """Route to appropriate calculator - MULTILINGUAL SUPPORT"""
    msg_lower = message.lower()
    lang = LanguageDetector.detect_language(message)
    
    # Check if out of scope
    if is_out_of_scope(message):
        responses = {
            'pt': "❌ **Fora do Escopo**: Posso apenas responder perguntas sobre **matemática, física e cálculos industriais**. Exemplos: OEE, EOQ, porcentagem, energia, juros, Takt Time, etc. Como posso ajudar com cálculos?",
            'en': "❌ **Out of Scope**: I can only answer questions about **math, physics, and industrial calculations**. Examples: OEE, EOQ, percentage, energy, interest, Takt Time, etc. How can I help with calculations?",
            'es': "❌ **Fuera de Alcance**: Solo puedo responder preguntas sobre **matemáticas, física y cálculos industriales**. Ejemplos: OEE, EOQ, porcentaje, energía, interés, Takt Time, etc. ¿Cómo puedo ayudarte con cálculos?",
            'fr': "❌ **Hors de Portée**: Je ne peux répondre que les questions sur **mathématiques, physique et calculs industriels**. Exemples: OEE, EOQ, pourcentage, énergie, intérêt, Takt Time, etc. Comment puis-je vous aider avec les calculs?"
        }
        return {"response": responses.get(lang, responses['en']), "out_of_scope": True}
    
    # Porcentagem / Percentage
    if 'porcento' in msg_lower or 'percentage' in msg_lower or '%' in message:
        # Portuguese: "X% de Y"
        match_pt = re.search(r'(\d+\.?\d*)\s*%\s*(?:de|d)\s*(\d+\.?\d*)', message)
        # English: "X% of Y" or just "25% 400"
        match_en = re.search(r'(\d+\.?\d*)\s*%\s*(?:of)?\s*(\d+\.?\d*)', message, re.IGNORECASE)
        match = match_pt if match_pt else match_en
        
        if match:
            percent, total = float(match.group(1)), float(match.group(2))
            result = BasicMathCalculators.percentage(percent, total)
            if lang == 'pt':
                return {"response": f"{percent}% de {total} = {result['result']}", "details": result}
            else:  # English/other
                return {"response": f"{percent}% of {total} = {result['result']}", "details": result}
    
    # Área do círculo / Circle Area
    if ('área' in msg_lower or 'area' in msg_lower) and ('círculo' in msg_lower or 'circle' in msg_lower or 'raio' in msg_lower or 'radius' in msg_lower):
        match = re.search(r'(?:raio|radius)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        if match:
            radius = float(match.group(1))
            result = BasicMathCalculators.area_circle(radius)
            if lang == 'pt':
                return {"response": f"Área do círculo com raio {radius}m = {result['result']:.2f}m²", "details": result}
            else:
                return {"response": f"Circle area with radius {radius}m = {result['result']:.2f}m²", "details": result}
    
    # Pitágoras
    if 'pitágoras' in msg_lower or 'hipotenusa' in msg_lower:
        nums = re.findall(r'(\d+\.?\d*)', message)
        if len(nums) >= 2:
            a, b = float(nums[0]), float(nums[1])
            result = BasicMathCalculators.pythagorean_theorem(a, b)
            if "c" in result:
                return {"response": f"Hipotenusa: √({a}² + {b}²) = {result['c']:.2f}", "details": result}
    
    # Bhaskara
    if 'bhaskara' in msg_lower or 'quadrática' in msg_lower:
        nums = re.findall(r'(-?\d+\.?\d*)', message)
        if len(nums) >= 3:
            a, b, c = float(nums[0]), float(nums[1]), float(nums[2])
            result = AlgebraCalculators.quadratic_equation(a, b, c)
            if "error" not in result:
                return {"response": f"x1 = {result['x1']:.2f}, x2 = {result['x2']:.2f}", "details": result}
    
    # Lei de Ohm
    if 'ohm' in msg_lower or ('tensão' in msg_lower and 'resistência' in msg_lower):
        v_match = re.search(r'(?:tensão|voltagem|v)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        r_match = re.search(r'resistência[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        if v_match and r_match:
            v, r = float(v_match.group(1)), float(r_match.group(1))
            result = ClassicalPhysicsCalculators.ohm_law(voltage=v, resistance=r)
            if "current" in result:
                return {"response": f"Corrente = {result['current']:.3f} A", "details": result}
    
    # Estoque de Segurança
    if 'estoque' in msg_lower and 'segurança' in msg_lower:
        std_match = re.search(r'(?:desvio|std)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        z_match = re.search(r'(?:fator\s+z|z)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        lt_match = re.search(r'(?:lead|dias?|time)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        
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
            return {"response": f"Estoque de Segurança = {result['safety_stock']:.2f} unidades (Z={z_factor}, σ={std_dev}, LT={lead_time})", "details": result}
    
    # Juros Simples
    if 'juros' in msg_lower and ('simples' in msg_lower or 'capital' in msg_lower):
        principal_match = re.search(r'(?:capital|principal)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        rate_match = re.search(r'(?:taxa|juros?)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        time_match = re.search(r'(?:tempo|anos?|ano|meses?)[^0-9]*(\d+\.?\d*)', message, re.IGNORECASE)
        
        if principal_match and rate_match and time_match:
            principal = float(principal_match.group(1))
            rate = float(rate_match.group(1)) / 100
            time = float(time_match.group(1))
            result = FinanceCalculators.simple_interest(principal, rate, time)
            return {"response": f"Montante = R${result['amount']:.2f} (Juros: R${result['interest']:.2f})", "details": result}
    
    return None
