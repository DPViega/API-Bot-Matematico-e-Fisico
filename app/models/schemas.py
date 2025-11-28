"""
╔════════════════════════════════════════════════════════════════════════════╗
║                      SCHEMAS DE REQUISIÇÃO/RESPOSTA                       ║
║              Validação de dados com Pydantic para a API REST              ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

from pydantic import BaseModel, Field


# ═══════════════════════════════════════════════════════════════════════════
# SCHEMA DE REQUISIÇÃO
# ═══════════════════════════════════════════════════════════════════════════

class ChatRequest(BaseModel):
    """
    Modelo de requisição para o endpoint de chat.
    
    Validação:
    - message: Obrigatória, mínimo 1 caractere
    """
    message: str = Field(
        ..., 
        min_length=1, 
        description="Mensagem do usuário (português, inglês, espanhol ou francês)"
    )


# ═══════════════════════════════════════════════════════════════════════════
# SCHEMA DE RESPOSTA
# ═══════════════════════════════════════════════════════════════════════════

class ChatResponse(BaseModel):
    """
    Modelo de resposta do endpoint de chat.
    
    Retorno:
    - response: Resposta do agente de IA em PT-BR ou no idioma detectado
    """
    response: str = Field(
        ..., 
        description="Resposta do agente (cálculo, erro ou mensagem de escopo)"
    )
