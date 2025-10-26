# 🚀 AI Development Platform

An advanced AI-powered development platform that enables building full-stack, production-ready applications through natural language prompts, similar to Emergent, Perplexity, and Comet Assistant.

## ✨ Features

- **🎯 Natural Language to Code**: Describe your application in plain English and get production-ready code
- **🤖 Multi-Agent System**: Powered by LangGraph with specialized agents:
  - **Planner Agent**: Analyzes requirements and creates project architecture
  - **Coder Agent**: Generates clean, documented code following best practices
  - **Reviewer Agent**: Reviews code quality, security, and performance
- **💬 AI Chat Assistant**: Interactive assistant for code help and guidance
- **⚡ Quick Code Generation**: Generate code snippets on-demand
- **📁 Project Management**: Track and manage multiple projects
- **🔍 Code Review**: Automated code analysis and suggestions
- **🎨 Modern UI**: Beautiful Streamlit interface

## 🏗️ Architecture

```
ai_dev_platform/
├── backend/              # FastAPI backend
│   └── main.py          # API endpoints
├── frontend/            # Streamlit frontend
│   └── app.py          # UI application
├── agents/              # LangGraph agents
│   └── workflow.py     # Agent orchestration
├── models/              # Data models
│   ├── schemas.py      # Pydantic schemas
│   └── llm.py          # LLM integration
├── database/            # Database layer
│   ├── models.py       # SQLAlchemy models
│   ├── connection.py   # DB connection
│   └── __init__.py     # Initialization
└── requirements.txt     # Dependencies
```

## 🛠️ Tech Stack

- **Backend**: FastAPI 0.115.6
- **Frontend**: Streamlit
- **AI Framework**: LangGraph 0.4.7
- **LLM Models**: Llama 3.1, Mistral (via Ollama)
- **Database**: SQLite with SQLAlchemy
- **Validation**: Pydantic 2.9.2
- **Language**: Python 3.13.3

## 📋 Prerequisites

- **Python 3.13.3** installed
- **Ollama** installed and running
- **Windows** environment (or Linux/Mac with minor adjustments)

## 🚀 Quick Start

### 1. Install Ollama

Download and install Ollama from: https://ollama.ai/

### 2. Pull Required Models

```bash
# Pull Llama 3.1
ollama pull llama3.1

# Pull Mistral
ollama pull mistral
```

Verify models are available:
```bash
ollama list
```

### 3. Clone and Setup

```bash
# Navigate to project directory
cd ai_dev_platform

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Initialize Database

```bash
python -c "from database.connection import init_db; init_db()"
```

Or run the initialization script:
```bash
python database/__init__.py
```

### 5. Start the Backend

Open a terminal and run:

```bash
python backend/main.py
```

The API will start on: `http://localhost:8000`

API Documentation available at: `http://localhost:8000/docs`

### 6. Start the Frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

The UI will open automatically in your browser at: `http://localhost:8501`

## 📖 Usage Guide

### Creating a Project

1. **Navigate to Home Page**
2. **Enter Project Details**:
   - Project Name: e.g., "Todo API"
   - Description: Describe your application in natural language
   - Tech Stack: Select preferred technologies (optional)
3. **Click "Create Project"**
4. **Wait for Generation**: The AI will plan, code, and review your project
5. **View Results**: Check the Projects page for generated code

### Chat with AI Assistant

1. **Go to Chat Assistant** page
2. **Ask questions** about:
   - How to implement features
   - Code explanations
   - Best practices
   - Debugging help
3. **Get instant responses** from the AI

### Quick Code Generation

1. **Navigate to Quick Generate** page
2. **Describe the code** you need
3. **Select file type** (Python, JavaScript, etc.)
4. **Click Generate**
5. **Download or copy** the generated code

## 🔧 Configuration

### Environment Variables (Optional)

Create a `.env` file for custom configuration:

```env
# Ollama Configuration
OLLAMA_HOST=http://localhost:11434
DEFAULT_MODEL=llama3.1

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# Database
DATABASE_URL=sqlite:///./ai_dev_platform.db
```

### Model Selection

You can specify which model to use for different tasks:

- **Llama 3.1**: Better for complex reasoning and planning
- **Mistral**: Faster, good for code review and quick tasks

Edit `models/llm.py` to change default model preferences.

## 📚 API Endpoints

### Projects

- `POST /api/projects` - Create new project
- `GET /api/projects` - List all projects
- `GET /api/projects/{id}` - Get project details
- `PUT /api/projects/{id}` - Update project
- `DELETE /api/projects/{id}` - Delete project
- `GET /api/projects/{id}/files` - Get project files

### Chat

- `POST /api/chat` - Send chat message

### Code Generation

- `POST /api/generate-code` - Generate code snippet

### Health

- `GET /health` - Check system health

Full API documentation: `http://localhost:8000/docs`

## 🎯 Example Prompts

### Web Applications

```
Create a blog platform with user authentication, post creation, 
comments, and a responsive design using React and FastAPI
```

### APIs

```
Build a REST API for an e-commerce store with product management, 
shopping cart, order processing, and payment integration
```

### Data Analysis

```
Create a data analysis pipeline that reads CSV files, performs 
statistical analysis, generates visualizations, and exports reports
```

### CLI Tools

```
Build a command-line tool for managing todos with add, list, 
complete, and delete operations, storing data in SQLite
```

## 🔍 Agent Workflow

The platform uses a multi-agent system powered by LangGraph:

1. **Planner Agent** (Llama 3.1):
   - Analyzes user requirements
   - Creates project architecture
   - Defines file structure
   - Plans implementation steps

2. **Coder Agent** (Llama 3.1):
   - Generates code for each file
   - Follows best practices
   - Adds documentation
   - Implements error handling

3. **Reviewer Agent** (Mistral):
   - Reviews generated code
   - Checks for security issues
   - Suggests improvements
   - Validates quality

## 🐛 Troubleshooting

### Ollama Connection Issues

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Restart Ollama service
# Windows: Restart Ollama app
# Linux: systemctl restart ollama
```

### Model Not Found

```bash
# List available models
ollama list

# Pull missing models
ollama pull llama3.1
ollama pull mistral
```

### Database Errors

```bash
# Reinitialize database
rm ai_dev_platform.db
python -c "from database.connection import init_db; init_db()"
```

### Port Already in Use

```bash
# Kill process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:8000 | xargs kill -9
```

## 🧪 Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests (when implemented)
pytest tests/ -v
```

## 📊 Database Schema

- **projects**: Stores project metadata
- **generated_files**: Stores generated code files
- **conversations**: Stores chat history
- **templates**: Reusable project templates
- **agent_executions**: Logs agent activity

## 🔐 Security Considerations

- API is currently open - add authentication for production
- Validate all user inputs
- Sanitize generated code before execution
- Use environment variables for sensitive data
- Enable CORS only for trusted origins

## 🚀 Production Deployment

### Backend

```bash
# Use production ASGI server
pip install gunicorn
gunicorn backend.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Database

- Switch to PostgreSQL or MySQL for production
- Update `DATABASE_URL` in configuration
- Run migrations for schema changes

### Frontend

- Deploy Streamlit on Streamlit Cloud or custom server
- Configure proper API endpoints
- Enable authentication

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] Add user authentication
- [ ] Support more LLM models
- [ ] Add code testing generation
- [ ] Implement project versioning
- [ ] Add deployment automation
- [ ] Enhance code review feedback
- [ ] Support more programming languages
- [ ] Add real-time collaboration

## 📝 License

MIT License - Feel free to use and modify for your needs.

## 🙏 Acknowledgments

- **Anthropic** - Claude AI assistance
- **Ollama** - Local LLM runtime
- **Meta** - Llama models
- **Mistral AI** - Mistral models
- **LangChain** - LangGraph framework

## 📧 Support

For issues and questions:
- Check the troubleshooting section
- Review API documentation at `/docs`
- Examine agent logs for debugging

## 🎓 Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Ollama Documentation](https://github.com/ollama/ollama)

---

**Built with ❤️ using Python 3.13.3, FastAPI, Streamlit, LangGraph, and LLMs**
