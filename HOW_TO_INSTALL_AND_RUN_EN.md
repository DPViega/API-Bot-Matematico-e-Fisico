# 🚀 How to Install and Run the API - Simple Guide (English)

> **For complete beginners** 👶

---

## 🎯 What you need to know

Think of the API as a **math robot** that needs a computer to run on. You have 3 options:

1. **On your PC/Mac** (Locally) - To test and play
2. **With Docker** (Containerized) - More secure and professional
3. **In the Cloud** (Publicly) - For other people to use

---

## 📱 OPTION 1: Run LOCALLY (On Your Computer)

### For Complete Beginners (Windows/Mac/Linux)

**What is "locally"?** It means running the robot on your own computer, like installing a video game.

### Step 1: Install Python

1. Go to: https://www.python.org/downloads/
2. Click **Download Python 3.11** (or latest version)
3. Run the installer
4. **IMPORTANT**: Check "Add Python to PATH"

### Step 2: Open Terminal/Command Prompt

- **Windows**: Search for "cmd" or "PowerShell"
- **Mac**: Search for "Terminal"
- **Linux**: Open Terminal (you know this already)

### Step 3: Navigate to Your Project Folder

```bash
cd /path/to/your/project
```

**Example on Windows:**
```bash
cd C:\Users\YourName\Documents\chat-api-agent
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**What is this?** We're installing the "superpowers" that the math robot needs.

### Step 5: Run the API

```bash
uvicorn main:app --host 0.0.0.0 --port 5000
```

**Done!** You'll see:
```
Uvicorn running on http://0.0.0.0:5000
```

### Test the API

Open your browser and go to:
```
http://localhost:5000/docs
```

You'll see a beautiful page with a "Try it out" button 🎉

---

## 🐳 OPTION 2: Run with DOCKER (More Professional and Secure)

### What is Docker?

Think of Docker as a **glass jar** where you put your robot inside. Nobody can mess with it, and it works the same on any computer!

### Prerequisites: Install Docker

1. Go to: https://www.docker.com/products/docker-desktop
2. Download **Docker Desktop** (Windows/Mac) or **Docker Engine** (Linux)
3. Install normally

### Step 1: Create a `Dockerfile`

In your project folder, create a file called `Dockerfile` (no extension):

```dockerfile
# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 5000
EXPOSE 5000

# Command to run the API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5000"]
```

### Step 2: Create a `.dockerignore` file

In your project folder, create `.dockerignore`:

```
__pycache__
*.pyc
.env
.git
.gitignore
```

### Step 3: Build the Docker Image

```bash
docker build -t chat-api-agent:latest .
```

**What is this?** We're creating a "mold" of the jar with the robot inside.

### Step 4: Run the Container

```bash
docker run -p 5000:5000 chat-api-agent:latest
```

**Done!** Access: http://localhost:5000/docs

---

## 🌍 OPTION 3: Run PUBLICLY (In the Cloud)

### What's the Most Secure Option?

**Replit** is the easiest and safest for beginners!

### Method 1: Replit (Recommended for Beginners)

1. Go to: https://replit.com
2. Create an account
3. Click **"Create"** → **"Import from GitHub"**
4. Paste your GitHub repository URL
5. Click **"Run"** 🚀

**Done!** Your API is live!

Your URL will be something like:
```
https://your-project.your-username.repl.co
```

### Method 2: Heroku (A bit more complex)

1. Go to: https://www.heroku.com
2. Create an account
3. Click **"Create New App"**
4. Follow the steps to connect your GitHub
5. Click **"Deploy"**

### Method 3: AWS/Google Cloud (For Professionals)

If you want something professional:
- **AWS**: https://aws.amazon.com
- **Google Cloud**: https://cloud.google.com
- **Microsoft Azure**: https://azure.microsoft.com

But I recommend starting with **Replit**!

---

## 🔐 SECURITY - How to Protect Your API

### ⚠️ IMPORTANT: Never Expose Your Keys!

If your API uses API keys (like OpenAI), **NEVER** leave them in the code!

### How to Do It Safely:

#### 1. Use Environment Variables

**Create a `.env` file:**
```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```

#### 2. Never Commit `.env` to GitHub

Add to `.gitignore`:
```
.env
*.env
.env.local
```

#### 3. In Production (Replit/Heroku/Cloud)

- Go to **Settings** → **Environment Variables**
- Add your keys there
- The application will read them automatically

### Safe Example:

```python
import os

# ✅ SAFE - Reads from environment
api_key = os.getenv("OPENAI_API_KEY")

# ❌ UNSAFE - Key in code!
# api_key = "sk-1234567890abcdef"
```

---

## 🧪 Testing Your API

### Local Test (On your PC)

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 20% of 500?"}'
```

### Public Test (When it's online)

```bash
curl -X POST https://your-project.your-username.repl.co/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 20% of 500?"}'
```

---

## 📊 Comparison of 3 Options

| Aspect | Locally | Docker | Replit/Cloud |
|--------|---------|--------|--------------|
| **Difficulty** | ⭐⭐ Easy | ⭐⭐⭐ Medium | ⭐ Very Easy |
| **Security** | ⚠️ Normal | ✅ Good | ✅✅ Excellent |
| **Other people use it?** | ❌ No | ❌ No | ✅ Yes |
| **Always available?** | ❌ Only if PC is on | ❌ Only if running | ✅ Always |
| **Cost** | 💰 Just PC | 💰 Just PC | 💵 Can be free |

---

## 🎯 My Recommendation

### For Beginners:
👉 **Start with LOCALLY** to understand how it works

### For Small Projects:
👉 **Use REPLIT** - More secure and simple

### For Professional Applications:
👉 **Use DOCKER + AWS/GCP** - More control

---

## ❓ Common Questions

**Q: Can I run the API 24 hours?**
- Locally: Only if you leave your PC on
- Docker: Yes, if you keep the container running
- Replit/Cloud: Yes, always available

**Q: How much does it cost?**
- Locally: Free
- Docker: Free (plus a few cents for electricity)
- Replit: Free up to 1GB/month
- AWS/Heroku: Starting from $5/month

**Q: How do I share with other people?**
- Locally: You can't (your PC isn't accessible from outside)
- Docker: You can share the image
- Replit/Cloud: Just give them the URL!

---

## 🚀 Next Steps

1. Choose an option (I recommend Local first!)
2. Follow the step-by-step
3. Test the API
4. When you're comfortable, move to the Cloud

---

**Good luck! If you have any doubts, re-read this guide! 📚**
