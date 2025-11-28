"""
╔════════════════════════════════════════════════════════════════════════════╗
║                    ROTAS DA API REST - ENDPOINTS                          ║
║               / (root), /health, /chat, /docs (Swagger)                   ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

import logging
from fastapi import APIRouter, HTTPException, status
import httpx

from app.models.schemas import ChatRequest, ChatResponse
from app.agents.agent_config import get_agent
from app.core.config import settings

logger = logging.getLogger(__name__)
router = APIRouter()




# ═══════════════════════════════════════════════════════════════════════════
# ENDPOINT RAIZ - INFORMAÇÕES DA API
# ═══════════════════════════════════════════════════════════════════════════

@router.get("/", tags=["Root"])
async def root() -> dict:
    """
    Endpoint raiz com informações básicas da API.
    
    Retorna:
        Informações sobre a API e endpoints disponíveis
    """
    return {
        "name": "Chat AI Agent API",
        "version": "1.0.0",
        "description": "API REST com agente de IA multilíngue (PT, EN, ES, FR) para cálculos matemáticos, físicos e industriais",
        "endpoints": {
            "root": "/",
            "health": "/health",
            "chat": "/chat",
            "docs": "/docs"
        }
    }




# ═══════════════════════════════════════════════════════════════════════════
# ENDPOINT DE HEALTH CHECK - VERIFICAÇÃO DE STATUS
# ═══════════════════════════════════════════════════════════════════════════

@router.get("/health", tags=["Health"])
async def health_check() -> dict:
    """
    Verifica o status da API e conexão com Ollama.
    
    Retorna:
        Status: ok | Status do Ollama | Modelo em uso
    
    Exceções:
        HTTPException: Se a API estiver indisponível
    """
    ollama_connected = False
    
    try:
        # Tenta conectar ao servidor Ollama
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{settings.ollama_base_url}/api/tags")
            ollama_connected = response.status_code == 200
    except Exception as e:
        logger.warning(f"⚠️ Não foi possível conectar ao Ollama: {str(e)}")
        ollama_connected = False
    
    return {
        "status": "✅ ok" if ollama_connected else "⚠️ parcial",
        "ollama_connected": ollama_connected,
        "model": settings.ollama_model,
        "agent": settings.agent_name
    }




# ═══════════════════════════════════════════════════════════════════════════
# ENDPOINT DE CHAT - PROCESSAMENTO DE MENSAGENS
# ═══════════════════════════════════════════════════════════════════════════

@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Processa mensagens do usuário com o agente de IA.
    
    Funcionalidades:
    - Auto-detecta idioma (PT, EN, ES, FR)
    - Realiza cálculos matemáticos automaticamente
    - Valida escopo (apenas math/physics/industrial)
    - Responde com 100% de certeza
    
    Args:
        request: ChatRequest com mensagem do usuário
    
    Retorna:
        ChatResponse com resposta do agente
    
    Exceções:
        HTTPException: Se o processamento falhar ou Ollama indisponível
    """
    try:
        logger.info(f"📨 Processando mensagem: {request.message[:50]}...")
        
        # Obtém instância do agente
        agent = get_agent()
        
        # Processa a mensagem
        try:
            response = agent.run(request.message)
            logger.info(f"✅ Resposta gerada: {response[:50]}...")
            
            return ChatResponse(response=response)
            
        except Exception as agent_error:
            logger.error(f"❌ Erro do agente: {str(agent_error)}")
            
            # Verifica se é erro de conexão
            if "connection" in str(agent_error).lower() or "refused" in str(agent_error).lower():
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="❌ Serviço Ollama indisponível. Certifique-se de que o Ollama está rodando."
                )
            
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"❌ Erro ao processar mensagem: {str(agent_error)}"
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Erro inesperado: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="❌ Erro inesperado na API"
        )
