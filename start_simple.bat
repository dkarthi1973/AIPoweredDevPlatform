@echo off
REM Simple startup script for AI Development Platform
echo Starting AI Development Platform...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start backend
echo Starting backend...
start "Backend" cmd /k python run_backend.py

REM Wait for backend to start
timeout /t 3 >nul

REM Start frontend
echo Starting frontend...
start "Frontend" cmd /k python run_frontend.py

echo.
echo Platform started! Check the opened windows.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:8501
pause
