"""
Main Entry Point for AI Development Platform
Handles initialization and startup orchestration
"""
import sys
import os
import subprocess
import time
import signal
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))


class PlatformManager:
    """Manages the startup and shutdown of the platform"""
    
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        self.ollama_process = None
    
    def check_python_version(self):
        """Check if Python version is compatible"""
        version = sys.version_info
        if version.major != 3 or version.minor < 11:
            print("⚠️  Warning: Python 3.11+ recommended. You have:", sys.version)
            return False
        print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    
    def check_ollama(self):
        """Check if Ollama is running"""
        try:
            import requests
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            if response.status_code == 200:
                print("✅ Ollama is running")
                return True
        except:
            pass
        
        print("❌ Ollama is not running")
        print("   Please start Ollama:")
        print("   - Windows: Start Ollama app")
        print("   - Linux/Mac: Run 'ollama serve'")
        return False
    
    def check_models(self):
        """Check if required models are available"""
        try:
            import requests
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            if response.status_code == 200:
                models = response.json().get('models', [])
                model_names = [m['name'] for m in models]
                
                has_llama = any('llama3.1' in name for name in model_names)
                has_mistral = any('mistral' in name for name in model_names)
                
                if has_llama and has_mistral:
                    print("✅ Required models available")
                    return True
                else:
                    print("⚠️  Missing models. Please run:")
                    if not has_llama:
                        print("   ollama pull llama3.1")
                    if not has_mistral:
                        print("   ollama pull mistral")
                    return False
        except:
            return False
    
    def initialize_database(self):
        """Initialize the database"""
        try:
            from database.connection import init_db
            init_db()
            print("✅ Database initialized")
            return True
        except Exception as e:
            print(f"❌ Database initialization failed: {e}")
            return False
    
    def install_dependencies(self):
        """Check if dependencies are installed"""
        try:
            import fastapi
            import streamlit
            import langgraph
            import ollama
            import pydantic
            print("✅ Dependencies installed")
            return True
        except ImportError as e:
            print(f"❌ Missing dependencies: {e}")
            print("   Run: pip install -r requirements.txt")
            return False
    
    def start_backend(self):
        """Start the FastAPI backend"""
        try:
            print("\n🚀 Starting backend server...")
            backend_script = PROJECT_ROOT / "backend" / "main.py"
            
            self.backend_process = subprocess.Popen(
                [sys.executable, str(backend_script)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=str(PROJECT_ROOT)
            )
            
            # Wait for backend to start
            time.sleep(3)
            
            # Check if it's running
            if self.backend_process.poll() is None:
                print("✅ Backend running on http://localhost:8000")
                print("   API Docs: http://localhost:8000/docs")
                return True
            else:
                print("❌ Backend failed to start")
                return False
                
        except Exception as e:
            print(f"❌ Error starting backend: {e}")
            return False
    
    def start_frontend(self):
        """Start the Streamlit frontend"""
        try:
            print("\n🎨 Starting frontend...")
            frontend_script = PROJECT_ROOT / "frontend" / "app.py"
            
            self.frontend_process = subprocess.Popen(
                [sys.executable, "-m", "streamlit", "run", str(frontend_script)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=str(PROJECT_ROOT)
            )
            
            # Wait for frontend to start
            time.sleep(3)
            
            if self.frontend_process.poll() is None:
                print("✅ Frontend running on http://localhost:8501")
                return True
            else:
                print("❌ Frontend failed to start")
                return False
                
        except Exception as e:
            print(f"❌ Error starting frontend: {e}")
            return False
    
    def stop_all(self):
        """Stop all running processes"""
        print("\n🛑 Shutting down...")
        
        if self.frontend_process:
            self.frontend_process.terminate()
            print("✅ Frontend stopped")
        
        if self.backend_process:
            self.backend_process.terminate()
            print("✅ Backend stopped")
        
        print("✅ Platform stopped successfully")
    
    def run(self):
        """Run the complete platform startup sequence"""
        print("="*60)
        print("   AI DEVELOPMENT PLATFORM")
        print("="*60)
        print()
        
        # Check prerequisites
        print("📋 Checking prerequisites...\n")
        
        if not self.check_python_version():
            print("\n⚠️  Python version warning - continuing anyway")
        
        if not self.install_dependencies():
            print("\n❌ Setup incomplete. Install dependencies first.")
            return False
        
        if not self.check_ollama():
            print("\n❌ Setup incomplete. Start Ollama first.")
            return False
        
        if not self.check_models():
            print("\n❌ Setup incomplete. Pull required models first.")
            return False
        
        # Initialize database
        print("\n📊 Initializing database...\n")
        if not self.initialize_database():
            print("\n⚠️  Database initialization warning - continuing anyway")
        
        # Start services
        print("\n🚀 Starting services...\n")
        
        if not self.start_backend():
            print("\n❌ Failed to start backend")
            return False
        
        if not self.start_frontend():
            print("\n❌ Failed to start frontend")
            self.stop_all()
            return False
        
        # Success
        print("\n" + "="*60)
        print("   ✅ PLATFORM STARTED SUCCESSFULLY!")
        print("="*60)
        print("\n📍 Access Points:")
        print("   • Frontend: http://localhost:8501")
        print("   • Backend:  http://localhost:8000")
        print("   • API Docs: http://localhost:8000/docs")
        print("\n💡 Tips:")
        print("   • Frontend will open automatically in your browser")
        print("   • Press Ctrl+C to stop the platform")
        print("   • Check logs if you encounter issues")
        print("\n" + "="*60)
        
        # Keep running until interrupted
        try:
            signal.signal(signal.SIGINT, lambda s, f: self.stop_all() or sys.exit(0))
            signal.signal(signal.SIGTERM, lambda s, f: self.stop_all() or sys.exit(0))
            
            print("\n⏳ Platform running... Press Ctrl+C to stop\n")
            
            while True:
                time.sleep(1)
                
                # Check if processes are still running
                if self.backend_process and self.backend_process.poll() is not None:
                    print("\n❌ Backend stopped unexpectedly")
                    self.stop_all()
                    return False
                
                if self.frontend_process and self.frontend_process.poll() is not None:
                    print("\n❌ Frontend stopped unexpectedly")
                    self.stop_all()
                    return False
                    
        except KeyboardInterrupt:
            self.stop_all()
            return True


def main():
    """Main entry point"""
    manager = PlatformManager()
    
    try:
        success = manager.run()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        manager.stop_all()
        sys.exit(1)


if __name__ == "__main__":
    main()
