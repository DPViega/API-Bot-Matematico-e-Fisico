"""API routes for the chat application"""
import logging
from fastapi import APIRouter, HTTPException, status
import httpx

from app.models.schemas import ChatRequest, ChatResponse
from app.agents.agent_config import get_agent
from app.core.config import settings

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/", tags=["Root"])
async def root() -> dict:
    """
    Root endpoint with basic API information.
    
    Returns:
        API information and endpoints
    """
    return {
        "name": "Chat AI Agent API",
        "version": "1.0.0",
        "description": "API REST com agente de IA capaz de realizar cálculos matemáticos",
        "endpoints": {
            "health": "/health",
            "chat": "/chat",
            "docs": "/docs"
        }
    }


@router.get("/health", tags=["Health"])
async def health_check() -> dict:
    """
    Health check endpoint that verifies API and Ollama status.
    
    Returns:
        Status information including Ollama connection
    
    Raises:
        HTTPException: If Ollama is not accessible
    """
    ollama_connected = False
    
    try:
        # Check if Ollama is running
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{settings.ollama_base_url}/api/tags")
            ollama_connected = response.status_code == 200
    except Exception as e:
        logger.warning(f"Could not connect to Ollama: {str(e)}")
        ollama_connected = False
    
    return {
        "status": "ok",
        "ollama_connected": ollama_connected,
        "model": settings.ollama_model
    }


@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Chat endpoint that processes user messages with the AI agent.
    
    The agent will automatically use the math calculator tool when needed
    for mathematical calculations.
    
    Args:
        request: ChatRequest with user message
    
    Returns:
        ChatResponse with agent's response
    
    Raises:
        HTTPException: If processing fails or Ollama is unavailable
    """
    try:
        logger.info(f"Processing chat message: {request.message}")
        
        # Get agent instance
        agent = get_agent()
        
        # Process message with agent
        try:
            response = agent.run(request.message)
            logger.info(f"Agent response: {response}")
            
            return ChatResponse(response=response)
            
        except Exception as agent_error:
            logger.error(f"Agent processing error: {str(agent_error)}")
            
            # Check if it's a connection error
            if "connection" in str(agent_error).lower() or "refused" in str(agent_error).lower():
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="Ollama service is not available. Please ensure Ollama is running."
                )
            
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Error processing message: {str(agent_error)}"
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )
