"""
Frontend Runner Script
Run this from the project root directory
"""
import sys
import os
import subprocess

# Ensure we're running from project root
project_root = os.path.dirname(os.path.abspath(__file__))
os.chdir(project_root)
sys.path.insert(0, project_root)

print("=" * 60)
print("  AI Development Platform - Frontend UI")
print("=" * 60)
print()
print(f"Project Root: {project_root}")
print()

try:
    print("Starting Streamlit server...")
    print("Frontend UI: http://localhost:8501")
    print()
    print("Press CTRL+C to stop")
    print("=" * 60)
    print()
    
    # Run streamlit
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", 
        "frontend/app.py",
        "--server.port", "8501",
        "--server.address", "localhost"
    ])
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print()
    print("Make sure you:")
    print("1. Activated virtual environment: venv\\Scripts\\activate")
    print("2. Installed dependencies: pip install -r requirements.txt")
    print("3. Are in the project root directory")
    sys.exit(1)
except KeyboardInterrupt:
    print("\n\nFrontend stopped.")
except Exception as e:
    print(f"❌ Error starting frontend: {e}")
    sys.exit(1)
