"""Application configuration using Pydantic Settings"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings managed through environment variables"""
    
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama2"
    agent_name: str = "MathChatAgent"
    log_level: str = "INFO"
    
    class Config:
        """Pydantic config"""
        env_file = ".env"
        case_sensitive = False


settings = Settings()
