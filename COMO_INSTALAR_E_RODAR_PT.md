# 🚀 Como Instalar e Rodar a API - Guia Simples (PT-BR)

> **Para quem quer entender do ZERO** 👶

---

## 🎯 O que você precisa saber

Pense na API como um **robô matemático** que precisa de um computador para rodar. Você tem 3 opções:

1. **No seu PC/Mac** (Localmente) - Para testar e brincar
2. **Com Docker** (Containerizado) - Mais seguro e profissional
3. **Na Nuvem** (Publicamente) - Para que outras pessoas usem

---

## 📱 OPÇÃO 1: Rodar LOCALMENTE (No Seu Computador)

### Para Iniciantes (Windows/Mac/Linux)

**O que é "localmente"?** É rodar o robô no seu próprio computador, tipo um jogo instalado.

### Passo 1: Instalar o Python

1. Vá para: https://www.python.org/downloads/
2. Clique em **Download Python 3.11** (ou versão mais recente)
3. Execute o instalador
4. **IMPORTANTE**: Marque a opção "Add Python to PATH"

### Passo 2: Abrir o Terminal/Prompt de Comando

- **Windows**: Procure por "cmd" ou "PowerShell"
- **Mac**: Procure por "Terminal"
- **Linux**: Abra o Terminal (já conhece)

### Passo 3: Ir para a Pasta do Projeto

```bash
cd /caminho/para/seu/projeto
```

**Exemplo no Windows:**
```bash
cd C:\Users\SeuNome\Documentos\chat-api-agent
```

### Passo 4: Instalar as Dependências

```bash
pip install -r requirements.txt
```

**O que é isso?** Estamos instalando os "superpoderes" que o robô matemático precisa.

### Passo 5: Rodar a API

```bash
uvicorn main:app --host 0.0.0.0 --port 5000
```

**Pronto!** Você verá:
```
Uvicorn running on http://0.0.0.0:5000
```

### Teste a API

Abra seu navegador e vá para:
```
http://localhost:5000/docs
```

Você verá uma página bonita com um botão "Try it out" 🎉

---

## 🐳 OPÇÃO 2: Rodar com DOCKER (Mais Profissional e Seguro)

### O que é Docker?

Pense em Docker como um **pote de vidro** que você coloca seu robô dentro. Ninguém consegue mexer nele, e funciona igual em qualquer computador!

### Pré-requisito: Instalar Docker

1. Vá para: https://www.docker.com/products/docker-desktop
2. Baixe o **Docker Desktop** (Windows/Mac) ou **Docker Engine** (Linux)
3. Instale normalmente

### Passo 1: Criar um arquivo `Dockerfile`

Na pasta do seu projeto, crie um arquivo chamado `Dockerfile` (sem extensão):

```dockerfile
# Use uma imagem Python oficial
FROM python:3.11-slim

# Defina o diretório de trabalho
WORKDIR /app

# Copie os arquivos do projeto
COPY . .

# Instale as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Exponha a porta 5000
EXPOSE 5000

# Comando para rodar a API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5000"]
```

### Passo 2: Criar um arquivo `.dockerignore`

Na pasta do projeto, crie `.dockerignore`:

```
__pycache__
*.pyc
.env
.git
.gitignore
```

### Passo 3: Construir a Imagem Docker

```bash
docker build -t chat-api-agent:latest .
```

**O que é isso?** Estamos criando um "molde" do pote com o robô dentro.

### Passo 4: Rodar o Container

```bash
docker run -p 5000:5000 chat-api-agent:latest
```

**Pronto!** Acesse: http://localhost:5000/docs

---

## 🌍 OPÇÃO 3: Rodar PUBLICAMENTE (Na Nuvem)

### Qual é a Opção Mais Segura?

**Replit** é a mais fácil e segura para iniciantes!

### Método 1: Replit (Recomendado para Iniciantes)

1. Vá para: https://replit.com
2. Crie uma conta
3. Clique em **"Create"** → **"Import from GitHub"**
4. Cole a URL do seu repositório GitHub
5. Clique em **"Run"** 🚀

**Pronto!** Sua API está no ar!

A URL será algo como:
```
https://seu-projeto.seu-usuario.repl.co
```

### Método 2: Heroku (Um pouco mais complexo)

1. Vá para: https://www.heroku.com
2. Crie uma conta
3. Clique em **"Create New App"**
4. Siga os passos para conectar seu GitHub
5. Clique em **"Deploy"**

### Método 3: AWS/Google Cloud (Para Profissionais)

Se você quer algo profissional:
- **AWS**: https://aws.amazon.com
- **Google Cloud**: https://cloud.google.com
- **Microsoft Azure**: https://azure.microsoft.com

Mas recomendo começar com **Replit**!

---

## 🔐 SEGURANÇA - Como Proteger Sua API

### ⚠️ IMPORTANTE: Nunca Exponha Suas Chaves!

Se sua API usar chaves de API (como OpenAI), **NUNCA** deixe-as no código!

### Como Fazer Seguro:

#### 1. Use Variáveis de Ambiente

**Crie um arquivo `.env`:**
```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```

#### 2. Nunca Comite `.env` no GitHub

Adicione ao `.gitignore`:
```
.env
*.env
.env.local
```

#### 3. Em Produção (Replit/Heroku/Cloud)

- Vá para **Settings** → **Environment Variables**
- Adicione suas chaves lá
- A aplicação lerá automaticamente

### Exemplo Seguro:

```python
import os

# ✅ SEGURO - Lê do ambiente
api_key = os.getenv("OPENAI_API_KEY")

# ❌ INSEGURO - Chave no código!
# api_key = "sk-1234567890abcdef"
```

---

## 🧪 Testando Sua API

### Teste Local (No seu PC)

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Quanto é 20% de 500?"}'
```

### Teste Público (Quando estiver no ar)

```bash
curl -X POST https://seu-projeto.seu-usuario.repl.co/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Quanto é 20% de 500?"}'
```

---

## 📊 Comparação das 3 Opções

| Aspecto | Localmente | Docker | Replit/Nuvem |
|---------|-----------|--------|--------------|
| **Dificuldade** | ⭐⭐ Fácil | ⭐⭐⭐ Médio | ⭐ Muito Fácil |
| **Segurança** | ⚠️ Normal | ✅ Boa | ✅✅ Ótima |
| **Outras pessoas usam?** | ❌ Não | ❌ Não | ✅ Sim |
| **Sempre disponível?** | ❌ Só se deixar PC ligado | ❌ Só se deixar rodando | ✅ Sempre |
| **Custo** | 💰 Só PC | 💰 Só PC | 💵 Pode ser grátis |

---

## 🎯 Minha Recomendação

### Para Iniciantes:
👉 **Comece com LOCALMENTE** para entender como funciona

### Para Pequenos Projetos:
👉 **Use REPLIT** - Mais seguro e simples

### Para Aplicações Profissionais:
👉 **Use DOCKER + AWS/GCP** - Mais controle

---

## ❓ Perguntas Comuns

**P: Posso rodar a API 24 horas?**
- Localmente: Só se deixar PC ligado
- Docker: Sim, se deixar o container rodando
- Replit/Nuvem: Sim, sempre disponível

**P: Quanto custa?**
- Localmente: Grátis
- Docker: Grátis (mais alguns centavos de energia)
- Replit: Grátis até 1GB/mês
- AWS/Heroku: A partir de $5/mês

**P: Como compartilho com outras pessoas?**
- Localmente: Não consegue (seu PC não é acessível de fora)
- Docker: Pode compartilhar a imagem
- Replit/Nuvem: Basta dar a URL!

---

## 🚀 Próximos Passos

1. Escolha uma opção (recomendo Localmente primeiro!)
2. Siga o passo-a-passo
3. Teste a API
4. Quando estiver confortável, suba para a Nuvem

---

**Boa sorte! Qualquer dúvida, releia este guia! 📚**
