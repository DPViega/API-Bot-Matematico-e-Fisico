"""Configuration for the AI agent"""
import logging
from typing import Optional

from app.core.config import settings
from app.agents.tools import MATH_TOOL

logger = logging.getLogger(__name__)

# Global agent instance
_agent_instance: Optional[object] = None


def initialize_agent() -> object:
    """
    Initialize and configure the AI agent.
    
    Sets up connection to Ollama, registers the math tool, and configures
    the agent's system prompt and behavior.
    
    Returns:
        Configured agent instance ready for use
    
    Raises:
        Exception: If agent initialization fails
    """
    global _agent_instance
    
    try:
        # Import here to avoid import errors if strands-agents is not installed
        from strands_agents import Agent
        
        # System prompt for the agent
        system_prompt = (
            f"Você é um assistente útil chamado {settings.agent_name} que pode responder perguntas gerais "
            "e realizar cálculos matemáticos. Quando receber uma pergunta que envolva cálculos, "
            "use a ferramenta de cálculo disponível. Responda sempre em português."
        )
        
        # Initialize agent with Ollama
        agent = Agent(
            name=settings.agent_name,
            model=settings.ollama_model,
            base_url=settings.ollama_base_url,
            system_prompt=system_prompt,
            tools=[MATH_TOOL]
        )
        
        _agent_instance = agent
        logger.info(f"Agent {settings.agent_name} initialized successfully with model {settings.ollama_model}")
        return agent
        
    except ImportError:
        logger.error("strands-agents package not installed")
        raise Exception("strands-agents package is required. Install with: pip install strands-agents")
    except Exception as e:
        logger.error(f"Failed to initialize agent: {str(e)}")
        raise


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
            # Add any cleanup logic here if needed
            _agent_instance = None
    except Exception as e:
        logger.error(f"Error during agent cleanup: {str(e)}")
