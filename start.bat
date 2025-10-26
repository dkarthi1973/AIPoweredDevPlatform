@echo off
echo ========================================
echo   AI Development Platform - Startup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.13.3 from python.org
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Check if Ollama is running
echo Checking Ollama connection...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Ollama is not running
    echo Please start Ollama before continuing
    echo.
    echo Starting Ollama...
    start "" "ollama" serve
    timeout /t 5 >nul
)

echo [OK] Ollama is running
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo [OK] Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo Checking dependencies...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo [OK] Dependencies are up to date
echo.

REM Initialize database
echo Initializing database...
python init_db.py 2>nul
if errorlevel 1 (
    echo [WARNING] Database already initialized or error occurred
) else (
    echo [OK] Database initialized
)
echo.

REM Check if models are available
echo Checking Llama 3.1 model...
ollama list | findstr "llama3.1" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Pulling Llama 3.1 model... (this may take a while)
    ollama pull llama3.1
)

echo Checking Mistral model...
ollama list | findstr "mistral" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Pulling Mistral model... (this may take a while)
    ollama pull mistral
)

echo [OK] Models are ready
echo.

echo ========================================
echo   Starting AI Development Platform
echo ========================================
echo.

REM Start backend in a new window
echo Starting FastAPI backend on http://localhost:8000...
start "AI Dev Platform - Backend" cmd /k "call venv\Scripts\activate.bat && python run_backend.py"

REM Wait a moment for backend to start
timeout /t 3 >nul

REM Start frontend in a new window
echo Starting Streamlit frontend on http://localhost:8501...
start "AI Dev Platform - Frontend" cmd /k "call venv\Scripts\activate.bat && python run_frontend.py"

echo.
echo ========================================
echo   Platform Started Successfully!
echo ========================================
echo.
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Frontend UI: http://localhost:8501
echo.
echo Press any key to view logs or Ctrl+C to exit
pause >nul
