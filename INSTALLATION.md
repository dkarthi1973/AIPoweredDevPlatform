# 🚀 Complete Installation & Setup Guide

## Overview

This guide will walk you through setting up the AI Development Platform from scratch on Windows with Python 3.13.3, Ollama, and all required dependencies.

---

## ⚙️ System Requirements

- **OS**: Windows 10/11 (or Linux/Mac with minor adjustments)
- **RAM**: Minimum 8GB (16GB recommended)
- **Storage**: 10GB free space (for models and projects)
- **Internet**: Required for initial setup

---

## 📥 Step 1: Install Prerequisites

### 1.1 Install Python 3.13.3

1. Download from: https://www.python.org/downloads/
2. Run installer
3. ✅ **Check "Add Python to PATH"**
4. Click "Install Now"
5. Verify installation:
   ```bash
   python --version
   # Should show: Python 3.13.3
   ```

### 1.2 Install Ollama

1. Download from: https://ollama.ai/download
2. Run installer
3. Complete installation
4. Ollama will start automatically
5. Verify it's running:
   ```bash
   curl http://localhost:11434/api/tags
   ```

---

## 🤖 Step 2: Pull AI Models

Open Command Prompt or PowerShell:

```bash
# Pull Llama 3.1 (Primary model - ~4.7GB)
ollama pull llama3.1

# Pull Mistral (Secondary model - ~4.1GB)
ollama pull mistral

# Verify models are available
ollama list
```

You should see:
```
NAME            SIZE
llama3.1:latest    4.7GB
mistral:latest     4.1GB
```

---

## 📦 Step 3: Setup Project

### 3.1 Extract Project Files

Extract the `ai_dev_platform` folder to a location like:
```
C:\Projects\ai_dev_platform
```

### 3.2 Open Terminal in Project Directory

```bash
cd C:\Projects\ai_dev_platform
```

### 3.3 Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Your prompt should now show (venv)
```

### 3.4 Install Dependencies

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt

# This will install:
# - FastAPI, Streamlit, LangGraph
# - Pydantic, SQLAlchemy
# - Ollama, and more
```

---

## 🗄️ Step 4: Initialize Database

```bash
# Make sure you're in the project directory with venv activated
python -c "from database.connection import init_db; init_db()"

# You should see: "Database initialized successfully!"
```

This creates `ai_dev_platform.db` in your project directory.

---

## 🎯 Step 5: Start the Platform

### Option A: Automatic Start (Recommended)

```bash
start.bat
```

This will:
- Check all prerequisites
- Initialize database
- Start backend on port 8000
- Start frontend on port 8501
- Open browser automatically

### Option B: Manual Start

**Terminal 1 - Backend:**
```bash
cd C:\Projects\ai_dev_platform
venv\Scripts\activate
python backend\main.py
```

**Terminal 2 - Frontend:**
```bash
cd C:\Projects\ai_dev_platform
venv\Scripts\activate
streamlit run frontend\app.py
```

---

## ✅ Step 6: Verify Installation

### Check Backend
Open browser: http://localhost:8000/docs

You should see the FastAPI Swagger documentation.

### Check Frontend
Open browser: http://localhost:8501

You should see the AI Development Platform UI.

### Check Ollama Connection
In the UI, look for "✅ API Connected" in the sidebar.

---

## 🎓 Step 7: Create Your First Project

1. **Go to Home Page** (🏠 icon)

2. **Fill in Project Details:**
   - **Name**: "Todo API"
   - **Description**: "Create a REST API for managing todos with user authentication using FastAPI and SQLite"
   - **Tech Stack**: Select "Python" and "FastAPI"

3. **Click "🚀 Create Project"**

4. **Monitor Progress:**
   - Go to "📁 Projects" page
   - Watch status change from "pending" → "generating" → "completed"
   - This takes 1-3 minutes

5. **View Generated Code:**
   - Click "View Files"
   - Explore the generated code
   - Download if desired

---

## 🔧 Configuration (Optional)

### Environment Variables

Copy `.env.example` to `.env` and customize:

```bash
cp .env.example .env
```

Edit `.env`:
```env
# Change Ollama host if needed
OLLAMA_HOST=http://localhost:11434

# Change default model
DEFAULT_MODEL=llama3.1

# Change ports if needed
API_PORT=8000
STREAMLIT_SERVER_PORT=8501
```

---

## 🐛 Troubleshooting

### Issue: "Ollama not running"

**Solution:**
```bash
# Windows: Start Ollama app from Start menu
# Or run in terminal:
ollama serve
```

### Issue: "Model not found"

**Solution:**
```bash
ollama pull llama3.1
ollama pull mistral
```

### Issue: "Port already in use"

**Solution:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace <PID> with actual PID)
taskkill /PID <PID> /F
```

### Issue: "Module not found"

**Solution:**
```bash
# Reinstall dependencies
venv\Scripts\activate
pip install -r requirements.txt --force-reinstall
```

### Issue: "Database error"

**Solution:**
```bash
# Delete and reinitialize database
del ai_dev_platform.db
python -c "from database.connection import init_db; init_db()"
```

### Issue: "Python version mismatch"

**Solution:**
- Install Python 3.13.3 specifically
- Recreate virtual environment:
  ```bash
  rmdir /s venv
  python -m venv venv
  venv\Scripts\activate
  pip install -r requirements.txt
  ```

---

## 📊 System Health Check

Run this to check all components:

```bash
# Activate venv
venv\Scripts\activate

# Run main entry point
python main.py
```

This will check:
- ✅ Python version
- ✅ Dependencies installed
- ✅ Ollama running
- ✅ Models available
- ✅ Database initialized
- ✅ Backend started
- ✅ Frontend started

---

## 🎯 Usage Examples

### Example 1: REST API
```
Create a REST API for a blog platform with:
- User authentication with JWT
- Post creation and editing
- Comments system
- Tags and categories
- Search functionality
Use FastAPI, SQLAlchemy, and PostgreSQL
```

### Example 2: Web Dashboard
```
Build an analytics dashboard that:
- Displays sales metrics
- Shows interactive charts
- Filters by date range
- Exports reports to PDF
Use Streamlit and pandas
```

### Example 3: Data Pipeline
```
Create a data pipeline that:
- Reads CSV files from a directory
- Cleans and validates data
- Performs statistical analysis
- Generates visualizations
- Saves results to database
Use Python, pandas, and matplotlib
```

---

## 📚 Next Steps

1. **Read Documentation:**
   - `README.md` - Full documentation
   - `PROJECT_OVERVIEW.md` - Architecture details
   - API Docs - http://localhost:8000/docs

2. **Explore Features:**
   - Try chat assistant
   - Generate code snippets
   - Create different project types

3. **Customize:**
   - Add new prompt templates in `prompts/templates.py`
   - Modify agents in `agents/workflow.py`
   - Extend API in `backend/main.py`

4. **Run Tests:**
   ```bash
   pytest tests/ -v
   ```

---

## 🚀 Production Deployment

### Backend
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn backend.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend
```bash
# Run Streamlit with custom config
streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0
```

### Database
- Switch to PostgreSQL or MySQL
- Update `DATABASE_URL` in `.env`
- Run migrations if needed

---

## 💡 Tips for Best Results

1. **Be Specific**: More detailed prompts = better code
2. **Review Code**: Always review generated code before use
3. **Iterate**: Refine prompts based on results
4. **Use Templates**: Check `prompts/templates.py` for examples
5. **Monitor Resources**: Watch RAM usage when running models

---

## 🆘 Getting Help

1. **Check Documentation**: Read README.md and PROJECT_OVERVIEW.md
2. **Review Logs**: Check console output for errors
3. **Test Connection**: Use `/health` endpoint
4. **Verify Models**: Run `ollama list`
5. **Check Ports**: Ensure 8000 and 8501 are free

---

## 📞 Support Resources

- **API Documentation**: http://localhost:8000/docs
- **Ollama Docs**: https://github.com/ollama/ollama
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Streamlit Docs**: https://docs.streamlit.io/
- **LangGraph Docs**: https://langchain-ai.github.io/langgraph/

---

## ✅ Installation Complete!

You now have a fully functional AI Development Platform that can:
- ✅ Generate complete applications from descriptions
- ✅ Plan, code, and review projects automatically
- ✅ Provide coding assistance through chat
- ✅ Generate code snippets on demand
- ✅ Manage multiple projects
- ✅ Export and download generated code

**Start building amazing applications with AI! 🚀**

---

**Version**: 1.0.0  
**Last Updated**: October 2025  
**Status**: Production Ready  
