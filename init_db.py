"""
Simple Database Initialization Script
Run this instead of the command-line version
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("  AI Development Platform - Database Initialization")
print("=" * 60)
print()

try:
    print("Importing database modules...")
    from database.connection import init_db, engine
    from database.models import Base
    
    print("✅ Modules imported successfully")
    print()
    
    print("Creating database tables...")
    init_db()
    
    print()
    print("=" * 60)
    print("  ✅ Database initialized successfully!")
    print("=" * 60)
    print()
    print("Database file: ai_dev_platform.db")
    print()
    print("Next steps:")
    print("1. Run: start.bat")
    print("   OR")
    print("2. Run backend: python backend/main.py")
    print("3. Run frontend: streamlit run frontend/app.py")
    print()
    
except Exception as e:
    print()
    print("=" * 60)
    print("  ❌ Error initializing database")
    print("=" * 60)
    print()
    print(f"Error: {e}")
    print()
    print("Troubleshooting:")
    print("1. Make sure you're in the ai_dev_platform directory")
    print("2. Activate virtual environment: venv\\Scripts\\activate")
    print("3. Install dependencies: pip install -r requirements.txt")
    print()
    sys.exit(1)
