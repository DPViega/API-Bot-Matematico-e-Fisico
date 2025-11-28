# Chat AI Agent API

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)

Desenvolvimento de uma API REST usando **FastAPI** que se integra com um **Agente de IA** (Strands Agents SDK) capaz de realizar cálculos matemáticos através de ferramentas externas. O agente usa **Ollama** como LLM local.

## 🎯 Funcionalidades

- ✅ **Cálculos Matemáticos**: O agente identifica automaticamente quando usar a ferramenta de cálculo
- ✅ **Conversação Geral**: Responde perguntas que não requerem cálculos
- ✅ **Operações Suportadas**: Aritméticas (+, -, *, /) e funções matemáticas (sqrt, pow, abs, sin, cos, log, exp, etc.)
- ✅ **Validação de Input**: Usando Pydantic com mensagens de erro claras
- ✅ **Logging Informativo**: Rastreamento de requisições, uso de tools e erros
- ✅ **Tratamento de Erros**: Respostas apropriadas para offline/erros de processamento
- ✅ **Health Check**: Verificação de status da API e conexão com Ollama
- ✅ **Documentação Interativa**: FastAPI auto-docs (Swagger UI)

## 📋 Pré-requisitos

- Python 3.11 ou superior
- Ollama instalado e rodando
- pip (gerenciador de pacotes Python)

### Instalação do Ollama

1. Acesse [https://ollama.com/](https://ollama.com/)
2. Baixe e instale a versão para seu sistema operacional
3. Após instalar, abra um terminal e execute:

```bash
# Baixar o modelo llama2
ollama pull llama2

# Verificar se está rodando
ollama list
```

Ollama rodará por padrão em `http://localhost:11434`

## 🚀 Instalação e Execução

### 1. Clonar Repositório

```bash
git clone [url-do-repositorio]
cd chat-ai-agent
```

### 2. Configurar Variáveis de Ambiente

```bash
cp .env.example .env
# Editar .env conforme necessário (opcional)
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Executar a API

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

A API estará disponível em: **http://localhost:8000**

Documentação interativa: **http://localhost:8000/docs**

## 📡 Uso da API

### Health Check

Verificar status da API e conexão com Ollama:

```bash
curl http://localhost:8000/health
```

Resposta esperada:
```json
{
  "status": "ok",
  "ollama_connected": true,
  "model": "llama2"
}
```

### Chat - Cálculo Matemático

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Quanto é 1234 * 5678?"}'
```

### Chat - Pergunta Geral

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Quem descobriu o Brasil?"}'
```

### Usando Python

```python
import requests

# Cálculo matemático
response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Qual a raiz quadrada de 144?"}
)
print(response.json())
# Output: {"response": "A raiz quadrada de 144 é 12"}

# Pergunta geral
response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Qual a capital do Brasil?"}
)
print(response.json())
# Output: {"response": "A capital do Brasil é Brasília"}
```

## 💡 Exemplos de Perguntas

### Cálculos Matemáticos
- "Quanto é 1234 * 5678?"
- "Qual a raiz quadrada de 144?"
- "Calcule 2 elevado a 10"
- "Quanto é 100 dividido por 4?"
- "Qual é a raiz quadrada de 2?"
- "Calcule o seno de 0"

### Perguntas Gerais
- "Quem descobriu o Brasil?"
- "Qual a capital do Brasil?"
- "Quantos continentes existem?"
- "Qual é a maior montanha do mundo?"

## 🧪 Executar Testes

```bash
pytest
```

Ou com verbosidade:

```bash
pytest -v
```

## 📁 Estrutura do Projeto

```
chat-ai-agent/
├── .env.example              # Variáveis de ambiente (exemplo)
├── .gitignore               # Arquivos ignorados pelo Git
├── README.md                # Este arquivo
├── requirements.txt         # Dependências Python
├── main.py                  # Aplicação principal FastAPI
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py        # Endpoints da API
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── agent_config.py  # Configuração do agente
│   │   └── tools.py         # Ferramentas (calculadora)
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py       # Schemas Pydantic
│   └── core/
│       ├── __init__.py
│       └── config.py        # Configuração centralizada
└── tests/
    ├── __init__.py
    └── test_chat.py         # Testes unitários
```

## 🔧 Tecnologias Utilizadas

- **FastAPI** (0.104.1) - Framework web moderno e rápido
- **Uvicorn** (0.24.0) - Servidor ASGI
- **Strands Agents SDK** (>=0.1.0) - SDK para agentes de IA
- **Ollama** - LLM local
- **Pydantic** (2.5.0) - Validação de dados
- **Python-dotenv** (1.0.0) - Gerenciamento de variáveis de ambiente
- **Pytest** (7.4.3) - Framework de testes

## ⚙️ Configuração

### Variáveis de Ambiente (.env)

```env
# URL base do Ollama
OLLAMA_BASE_URL=http://localhost:11434

# Modelo a usar
OLLAMA_MODEL=llama2

# Nome do agente
AGENT_NAME=MathChatAgent

# Nível de logging
LOG_LEVEL=INFO
```

## 🐛 Troubleshooting

### "Connection refused" - Ollama não conecta

**Problema**: O erro `Connection refused` significa que Ollama não está rodando.

**Solução**:
1. Verifique se Ollama está instalado: `ollama --version`
2. Inicie Ollama (geralmente inicia automaticamente após instalação)
3. Em terminal separado, execute: `ollama serve`
4. Verifique se está rodando: `curl http://localhost:11434/api/tags`

### "Model not found" - Modelo não encontrado

**Problema**: O modelo llama2 não foi baixado.

**Solução**:
```bash
ollama pull llama2
```

### Erro de dependências

**Problema**: `ModuleNotFoundError: No module named 'strands_agents'`

**Solução**:
```bash
pip install -r requirements.txt --upgrade
```

### Porta 8000 já em uso

**Problema**: `Address already in use`

**Solução**: Use outra porta
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

## 🤝 Contribuição

Contribuições são bem-vindas! Por favor:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Padrões de Código

- Use type hints em todas as funções
- Escreva docstrings em português
- Mantenha PEP 8 compliance
- Adicione testes para novas funcionalidades

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

---

**Desenvolvido com ❤️ para demonstrar integração de agentes de IA com FastAPI**

Para dúvidas ou sugestões, abra uma issue no repositório.
