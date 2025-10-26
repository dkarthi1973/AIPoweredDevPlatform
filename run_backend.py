"""
Backend Runner Script
Run this from the project root directory
"""
import sys
import os

# Ensure we're running from project root
project_root = os.path.dirname(os.path.abspath(__file__))
os.chdir(project_root)
sys.path.insert(0, project_root)

print("=" * 60)
print("  AI Development Platform - Backend Server")
print("=" * 60)
print()
print(f"Project Root: {project_root}")
print()

# Import and run the backend
try:
    import uvicorn
    from backend.main import app
    
    print("Starting FastAPI server...")
    print("API Server: http://localhost:8000")
    print("API Docs: http://localhost:8000/docs")
    print()
    print("Press CTRL+C to stop")
    print("=" * 60)
    print()
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print()
    print("Make sure you:")
    print("1. Activated virtual environment: venv\\Scripts\\activate")
    print("2. Installed dependencies: pip install -r requirements.txt")
    print("3. Are in the project root directory")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error starting backend: {e}")
    sys.exit(1)
