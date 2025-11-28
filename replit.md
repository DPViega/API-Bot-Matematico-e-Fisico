# Chat AI Agent API - Replit Project

## Overview
FastAPI-based REST API with AI Agent (Strands Agents SDK) for mathematical calculations and general conversation using Ollama as the local LLM.

## Project Structure
- **main.py** - FastAPI application entry point
- **app/core/config.py** - Environment configuration (Pydantic Settings)
- **app/models/schemas.py** - Pydantic request/response models
- **app/agents/tools.py** - Mathematical calculator tool
- **app/agents/agent_config.py** - AI agent initialization and management
- **app/api/routes.py** - API endpoints (health, chat)
- **tests/test_chat.py** - Unit tests

## Key Features
- ✅ Mathematical calculations with tool use
- ✅ General conversation capability
- ✅ Health check endpoint
- ✅ Input validation with Pydantic
- ✅ Comprehensive logging
- ✅ Error handling for Ollama unavailability
- ✅ CORS enabled for development

## API Endpoints
- `GET /` - Root with API information
- `GET /health` - Health check and Ollama status
- `POST /chat` - Chat with AI agent
- `GET /docs` - Swagger UI documentation

## Setup & Execution
```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment (optional)
cp .env.example .env

# Run the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Testing
```bash
pytest -v
```

## Dependencies
- fastapi: Web framework
- uvicorn: ASGI server
- strands-agents: AI agent SDK
- pydantic: Data validation
- python-dotenv: Environment configuration
- httpx: HTTP client
- pytest: Testing framework

## Environment Variables
- OLLAMA_BASE_URL: Ollama service URL (default: http://localhost:11434)
- OLLAMA_MODEL: Model to use (default: llama2)
- AGENT_NAME: Agent name (default: MathChatAgent)
- LOG_LEVEL: Logging level (default: INFO)

## Status
Project structure created with all required modules and documentation.
Requires Ollama to be running locally for full functionality.
