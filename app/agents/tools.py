"""Mathematical tools for the AI agent"""
import math
import logging
from typing import Union

logger = logging.getLogger(__name__)


def math_calculator(expression: str) -> Union[float, str]:
    """
    Calculate mathematical expressions.
    
    Supports basic arithmetic operations (+, -, *, /) and mathematical functions
    like sqrt(), pow(), abs(), sin(), cos(), etc.
    
    Args:
        expression: Mathematical expression as string (e.g., "1234 * 5678")
    
    Returns:
        Calculated result or error message
    
    Raises:
        ValueError: For invalid expressions or division by zero
    """
    try:
        # Safe evaluation with math module functions available
        safe_dict = {
            'sqrt': math.sqrt,
            'pow': math.pow,
            'abs': abs,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log,
            'exp': math.exp,
            'floor': math.floor,
            'ceil': math.ceil,
            'pi': math.pi,
            'e': math.e,
        }
        
        result = eval(expression, {"__builtins__": {}}, safe_dict)
        
        # Format result
        if isinstance(result, float):
            if result == int(result):
                return int(result)
            return round(result, 10)
        
        logger.info(f"Calculated expression: {expression} = {result}")
        return result
        
    except ZeroDivisionError:
        error_msg = "Erro: Divisão por zero não é permitida"
        logger.warning(f"Division by zero attempted in expression: {expression}")
        return error_msg
    except Exception as e:
        error_msg = f"Erro ao calcular: {str(e)}"
        logger.error(f"Error calculating expression '{expression}': {str(e)}")
        return error_msg


# Tool definition for Strands Agents
MATH_TOOL = {
    "name": "math_calculator",
    "description": "Ferramenta para realizar cálculos matemáticos. Suporta operações básicas (+, -, *, /) e funções matemáticas como sqrt, pow, abs, sin, cos, tan, log, exp, floor, ceil. Use para resolver problemas que envolvam cálculos numéricos.",
    "function": math_calculator,
    "parameters": {
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "Expressão matemática a ser calculada (ex: '10 * 5', 'sqrt(144)', 'pow(2, 10)')"
            }
        },
        "required": ["expression"]
    }
}
