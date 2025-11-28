"""
╔════════════════════════════════════════════════════════════════════════════╗
║         Chat AI Agent API - Calculadora Multilíngue (PT, EN, ES, FR)      ║
║                   Realiza 100+ cálculos matemáticos                        ║
║              Regra Crítica: Só responde com 100% de certeza              ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.routes import router
from app.agents.agent_config import initialize_agent, cleanup_agent


# ═══════════════════════════════════════════════════════════════════════════
# CONFIGURAÇÃO DE LOGGING
# ═══════════════════════════════════════════════════════════════════════════

logging.basicConfig(
    level=settings.log_level,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════════════════════
# GERENCIAMENTO DO CICLO DE VIDA DA APLICAÇÃO
# ═══════════════════════════════════════════════════════════════════════════

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Gerencia o ciclo de vida da aplicação (inicialização e encerramento).
    
    Fases:
    - Startup: Inicializa o agente de IA
    - Shutdown: Libera recursos do agente
    """
    # ─── INICIALIZAÇÃO ────────────────────────────────────────────────────
    logger.info("🚀 Iniciando aplicação Chat AI Agent...")
    try:
        initialize_agent()
        logger.info("✅ Aplicação iniciada com sucesso!")
    except Exception as e:
        logger.error(f"❌ Erro ao iniciar aplicação: {str(e)}")
    
    yield
    
    # ─── ENCERRAMENTO ─────────────────────────────────────────────────────
    logger.info("🛑 Encerrando aplicação...")
    await cleanup_agent()
    logger.info("✅ Aplicação encerrada")


# ═══════════════════════════════════════════════════════════════════════════
# CRIAÇÃO E CONFIGURAÇÃO DA APLICAÇÃO FASTAPI
# ═══════════════════════════════════════════════════════════════════════════

app = FastAPI(
    title="Chat AI Agent API",
    version="1.0.0",
    description="API REST com agente de IA multilíngue para cálculos matemáticos, físicos e industriais",
    lifespan=lifespan
)

# ─── MIDDLEWARE CORS (Permite requisições de qualquer origem) ─────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── INCLUSÃO DE ROTAS ──────────────────────────────────────────────────
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
