# 🚀 Quick Start Guide

## Prerequisites Check

Before starting, ensure you have:
- [ ] Python 3.13.3 installed
- [ ] Ollama installed
- [ ] Windows OS (or Linux/Mac with adjustments)

## Installation Steps

### 1. Install Ollama

Download from: https://ollama.ai/download

### 2. Pull AI Models

Open terminal and run:
```bash
ollama pull llama3.1
ollama pull mistral
```

Verify:
```bash
ollama list
```

You should see both models listed.

### 3. Setup Project

```bash
# Navigate to project directory
cd ai_dev_platform

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 4. Initialize Database

```bash
python -c "from database.connection import init_db; init_db()"
```

### 5. Start the Platform

**Option A: Automatic (Recommended)**
```bash
start.bat
```

**Option B: Manual**

Terminal 1 (Backend):
```bash
venv\Scripts\activate
python backend\main.py
```

Terminal 2 (Frontend):
```bash
venv\Scripts\activate
streamlit run frontend\app.py
```

## Access URLs

- **Frontend UI**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## First Project

1. Open http://localhost:8501
2. Click "🏠 Home"
3. Fill in:
   - **Project Name**: "My First App"
   - **Description**: "Create a simple REST API for managing todos"
   - **Tech Stack**: Select "Python" and "FastAPI"
4. Click "🚀 Create Project"
5. Go to "📁 Projects" to see progress
6. Wait for generation to complete
7. View generated files!

## Testing the API

```bash
# Check health
curl http://localhost:8000/health

# List projects
curl http://localhost:8000/api/projects

# Chat
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "How do I create a REST API?"}'
```

## Common Issues

### "Ollama not running"
```bash
# Start Ollama
ollama serve
```

### "Model not found"
```bash
ollama pull llama3.1
ollama pull mistral
```

### "Port already in use"
```bash
# Windows - Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### "Module not found"
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Features to Try

1. **Create Projects**: Generate full applications from descriptions
2. **Chat Assistant**: Ask coding questions
3. **Quick Generate**: Generate code snippets
4. **View Code**: Inspect generated files
5. **Download Projects**: Export generated code

## Tips

- **Be Specific**: Detailed prompts generate better code
- **Review Code**: Always review AI-generated code before use
- **Iterate**: Refine your prompts for better results
- **Experiment**: Try different project types and tech stacks

## Example Prompts

**REST API:**
```
Create a REST API for a blog with user authentication, 
post creation, comments, and tags using FastAPI and PostgreSQL
```

**Web App:**
```
Build a task management web app with drag-and-drop boards, 
user authentication, and real-time updates using React and FastAPI
```

**Data Analysis:**
```
Create a data analysis pipeline that reads CSV files, 
performs statistical analysis, generates visualizations, 
and exports PDF reports
```

**CLI Tool:**
```
Build a command-line tool for file organization that can 
sort files by type, rename in bulk, and find duplicates
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the [API Documentation](http://localhost:8000/docs)
- Check [Prompt Templates](prompts/templates.py) for project types
- Run tests: `pytest tests/ -v`

## Support

- Check `README.md` for troubleshooting
- Review API docs at `/docs`
- Examine logs for errors

---

**Happy Coding! 🚀**
