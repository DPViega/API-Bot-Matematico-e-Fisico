# Prompt para Desenvolvimento do Projeto: API de Chat com Agente de IA

## 📋 Visão Geral

Desenvolver uma API REST usando **FastAPI** que se integra com um **Agente de IA** (Strands Agents SDK) capaz de realizar cálculos matemáticos através de ferramentas externas. O agente deve usar **Ollama** como LLM local.

---

## 🏗️ Estrutura do Projeto

```
chat-ai-agent/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── main.py
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── agent_config.py
│   │   └── tools.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── core/
│       ├── __init__.py
│       └── config.py
└── tests/
    ├── __init__.py
    └── test_chat.py
```

---

## 🔧 Requisitos Técnicos Detalhados

### 1. Configuração de Ambiente (.env.example)

Criar arquivo `.env.example` com as seguintes variáveis:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
AGENT_NAME=MathChatAgent
LOG_LEVEL=INFO
```

### 2. Dependências (requirements.txt)

```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
strands-agents>=0.1.0
python-dotenv==1.0.0
pydantic==2.5.0
pydantic-settings==2.1.0
```

### 3. Arquivo de Configuração (app/core/config.py)

Criar uma classe `Settings` usando `pydantic-settings` para gerenciar todas as variáveis de ambiente de forma tipada e validada.

**Requisitos:**
- Herdar de `BaseSettings`
- Incluir todos os campos do `.env`
- Configurar `env_file` e `case_sensitive`
- Criar instância global `settings`

### 4. Schemas (app/models/schemas.py)

Definir modelos Pydantic para:

**ChatRequest:**
- Campo `message`: string, obrigatório
- Validação: mínimo 1 caractere

**ChatResponse:**
- Campo `response`: string, obrigatório

### 5. Tool de Cálculo (app/agents/tools.py)

Implementar uma Tool de Cálculo Matemático que:
- Suporte operações básicas: `+`, `-`, `*`, `/`
- Suporte funções matemáticas: `sqrt()`, `pow()`, `abs()`, etc.
- Use a biblioteca `math` do Python
- Tenha descrição clara e detalhada para o agente entender quando usá-la
- Trate erros de divisão por zero e operações inválidas
- Retorne resultados formatados

**Exemplo de uso esperado:**
- Input: "1234 * 5678"
- Output: resultado numérico correto

### 6. Configuração do Agente (app/agents/agent_config.py)

Criar função `initialize_agent()` que:
- Configure conexão com Ollama usando as variáveis de ambiente
- Registre a Tool de Cálculo no agente
- Configure o comportamento conversacional do agente
- Configure system prompt adequado
- Retorne instância do agente pronta para uso

**System Prompt sugerido:**
"Você é um assistente útil que pode responder perguntas gerais e realizar cálculos matemáticos. Quando receber uma pergunta que envolva cálculos, use a ferramenta de cálculo disponível."

### 7. Rotas da API (app/api/routes.py)

Implementar as seguintes rotas:

**POST /chat**
- Recebe `ChatRequest`
- Processa mensagem com o agente
- Retorna `ChatResponse`
- Trata exceções e retorna erros apropriados

**GET /health**
- Retorna status da API
- Verifica conexão com Ollama
- Response: `{"status": "ok", "ollama_connected": true}`

**GET /**
- Rota raiz com informações básicas da API

### 8. Arquivo Principal (main.py)

Configurar:
- Inicialização da aplicação FastAPI com metadados:
  - `title`: "Chat AI Agent API"
  - `version`: "1.0.0"
  - `description`: descrição completa do projeto
- Inclusão das rotas usando `APIRouter`
- Configuração de CORS (permitir todas origens para desenvolvimento)
- Event handlers para startup e shutdown (inicializar/limpar agente)

### 9. README.md Completo

Criar documentação com as seguintes seções:

#### Seções Obrigatórias:

**1. Título e Descrição**
- Nome do projeto
- Breve descrição
- Badges (Python version, FastAPI, etc.)

**2. Funcionalidades**
- Lista de funcionalidades principais
- O que o agente pode fazer

**3. Pré-requisitos**
- Python 3.9+
- Ollama instalado e rodando
- Link para instalação do Ollama

**4. Instalação**
Passo a passo:
```bash
# 1. Clonar repositório
git clone [url]

# 2. Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Configurar variáveis de ambiente
cp .env.example .env
# Editar .env conforme necessário
```

**5. Configuração do Ollama**
```bash
# Instalar Ollama
# [Link para instalação]

# Baixar modelo
ollama pull llama2

# Verificar se está rodando
ollama list
```

**6. Execução**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**7. Uso da API**

Exemplos com curl:
```bash
# Health check
curl http://localhost:8000/health

# Chat - Cálculo matemático
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Quanto é 1234 * 5678?"}'

# Chat - Pergunta geral
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Quem descobriu o Brasil?"}'
```

Exemplos com Python:
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Qual a raiz quadrada de 144?"}
)
print(response.json())
```

**8. Exemplos de Perguntas**
- "Quanto é 1234 * 5678?"
- "Qual a raiz quadrada de 144?"
- "Calcule 2 elevado a 10"
- "Quanto é 100 dividido por 4?"
- "Quem descobriu o Brasil?" (teste sem tool)
- "Qual a capital do Brasil?" (teste sem tool)

**9. Estrutura do Projeto**
- Árvore de diretórios explicada

**10. Tecnologias Utilizadas**
- FastAPI
- Strands Agents SDK
- Ollama
- Pydantic
- Python-dotenv

**11. Troubleshooting**
Problemas comuns e soluções:
- Ollama não conecta
- Modelo não encontrado
- Erros de dependências

**12. Contribuição**
- Como contribuir
- Padrões de código

**13. Licença**
- MIT ou outra adequada

### 10. .gitignore

Criar arquivo `.gitignore` com:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# Environment Variables
.env
.env.local

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Testing
.pytest_cache/
.coverage
htmlcov/

# MyPy
.mypy_cache/
```

---

## ✅ Funcionalidades Esperadas

### 1. Cálculos Matemáticos
O agente deve identificar automaticamente quando usar a tool de cálculo para:
- Operações aritméticas básicas
- Funções matemáticas (raiz quadrada, potência, etc.)
- Expressões matemáticas complexas

### 2. Conversação Geral
Responder perguntas que não requerem cálculos:
- Conhecimento geral
- Perguntas sobre história, geografia, ciências
- Conversação casual

### 3. Validação de Input
- Validar entradas usando Pydantic
- Retornar erros 422 para inputs inválidos
- Mensagens de erro claras e descritivas

### 4. Logging
Implementar logs informativos:
- Requisições recebidas
- Uso de tools
- Respostas geradas
- Erros e exceções

### 5. Tratamento de Erros
Respostas apropriadas para:
- Ollama offline/não disponível
- Modelo não encontrado
- Erros de processamento
- Timeout de requisições

---

## 🧪 Testes Básicos

Incluir arquivo `tests/test_chat.py` com:

### Testes Obrigatórios:

```python
# 1. Teste do endpoint /health
def test_health_endpoint():
    # Verificar status 200
    # Verificar estrutura da resposta

# 2. Teste de cálculo matemático
def test_math_calculation():
    # Enviar "Quanto é 10 * 5?"
    # Verificar resposta contém "50"

# 3. Teste de pergunta geral
def test_general_question():
    # Enviar pergunta sem cálculo
    # Verificar resposta coerente

# 4. Teste de validação
def test_empty_message():
    # Enviar mensagem vazia
    # Verificar erro 422
```

Usar `pytest` e `httpx` para testes assíncronos.

---

## 📝 Boas Práticas

### Código
- ✅ Código limpo e bem comentado
- ✅ Type hints em todas as funções
- ✅ Docstrings nos módulos e funções principais
- ✅ Separação de responsabilidades (cada módulo com propósito único)
- ✅ Configuração centralizada em `config.py`
- ✅ Tratamento robusto de exceções
- ✅ Constantes em MAIÚSCULAS
- ✅ Nomes de variáveis descritivos

### Segurança
- ✅ Variáveis sensíveis em `.env`
- ✅ `.env` no `.gitignore`
- ✅ Validação de inputs
- ✅ Sanitização de outputs

### Performance
- ✅ Reutilizar instância do agente
- ✅ Connection pooling quando aplicável
- ✅ Timeout em requisições externas

### Documentação
- ✅ README completo e claro
- ✅ Comentários onde necessário
- ✅ Exemplos de uso práticos
- ✅ Documentação inline de endpoints (FastAPI auto-docs)

---

## 🚀 Comando de Execução Final

Ao final do desenvolvimento, o projeto deve ser executável com:

```bash
# Instalação
pip install -r requirements.txt

# Configuração
cp .env.example .env

# Execução
uvicorn main:app --reload

# Testes
pytest
```

A API estará disponível em: `http://localhost:8000`

Documentação interativa em: `http://localhost:8000/docs`

---

## 🎯 Critérios de Avaliação

O projeto será avaliado com base em:

1. **Funcionalidade** (40%)
   - API funcionando corretamente
   - Agente respondendo adequadamente
   - Tool de cálculo funcionando

2. **Qualidade do Código** (30%)
   - Organização e estrutura
   - Boas práticas
   - Type hints e validações

3. **Documentação** (20%)
   - README completo
   - Comentários adequados
   - Instruções claras

4. **Extras** (10%)
   - Testes implementados
   - Tratamento de erros robusto
   - Logging adequado
   - Features adicionais

---

## 💡 Dicas Importantes

- **Comece simples**: Faça funcionar primeiro, depois otimize
- **Teste frequentemente**: Teste cada componente conforme desenvolve
- **Use a documentação**: Consulte docs do FastAPI e Strands Agents
- **Commits significativos**: Use mensagens de commit descritivas
- **Pergunte quando necessário**: Se tiver dúvidas sobre Strands Agents SDK

---

## 📚 Referências

1. **FastAPI** - https://fastapi.tiangolo.com/
2. **Strands Agents SDK** - https://strandsagents.com/latest/documentation/docs/
3. **Ollama** - https://ollama.com/
4. **Python-dotenv** - https://pypi.org/project/python-dotenv/
5. **Pydantic** - https://docs.pydantic.dev/

---

**Importante**: Certifique-se de que o código está pronto para produção, bem documentado e fácil de entender para qualquer desenvolvedor que pegue o projeto posteriormente.

**Obs**: Mesmo que não consiga realizar todos os passos, envie para avaliação o que conseguiu implementar.

---

**Boa sorte! 💜 #dreamers**