"""
╔════════════════════════════════════════════════════════════════════════════╗
║                    CONFIGURAÇÕES DA APLICAÇÃO                             ║
║  Gerenciadas através de variáveis de ambiente (.env)                     ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

from pydantic_settings import BaseSettings


# ═══════════════════════════════════════════════════════════════════════════
# CLASSE DE CONFIGURAÇÕES
# ═══════════════════════════════════════════════════════════════════════════

class Settings(BaseSettings):
    """
    Configurações da aplicação gerenciadas por variáveis de ambiente.
    
    Variáveis:
    - ollama_base_url: URL do servidor Ollama (padrão: localhost:11434)
    - ollama_model: Modelo de IA a usar (padrão: llama2)
    - agent_name: Nome do agente (padrão: MathChatAgent)
    - log_level: Nível de logging (padrão: INFO)
    """
    
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama2"
    agent_name: str = "MathChatAgent"
    log_level: str = "INFO"
    
    class Config:
        """Configuração do Pydantic"""
        env_file = ".env"
        case_sensitive = False


# ═══════════════════════════════════════════════════════════════════════════
# INSTÂNCIA GLOBAL DE CONFIGURAÇÕES
# ═══════════════════════════════════════════════════════════════════════════

settings = Settings()
