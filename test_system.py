"""
Test Script - Verify AI Development Platform Components
Run this to check if everything is working
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("="*70)
print("  AI DEVELOPMENT PLATFORM - SYSTEM TEST")
print("="*70)
print()

# Test 1: Check Ollama
print("1️⃣  Testing Ollama Connection...")
print("-" * 70)
try:
    from models.llm import llm_manager
    
    # Check if Ollama is available
    health = llm_manager.check_health()
    print(f"   Ollama Health: {health}")
    
    if any(v["available"] for v in health.values()):
        print("   ✅ Ollama is running and models are available")
    else:
        print("   ⚠️  Ollama models not found")
        print("   Run: ollama pull llama3.1 && ollama pull mistral")
    
except Exception as e:
    print(f"   ❌ Error: {e}")

print()

# Test 2: Test LLM Generation
print("2️⃣  Testing LLM Generation...")
print("-" * 70)
try:
    from models.llm import llm_manager
    
    test_prompt = "Say 'Hello from AI!'"
    print(f"   Prompt: {test_prompt}")
    
    response = llm_manager.generate(
        prompt=test_prompt,
        model_name="llama3.1",
        temperature=0.7
    )
    
    print(f"   Response: {response[:100]}...")
    print("   ✅ LLM generation working!")
    
except Exception as e:
    print(f"   ❌ Error: {e}")
    print("   Make sure Ollama is running and models are pulled")

print()

# Test 3: Test Agent Workflow
print("3️⃣  Testing Agent Workflow...")
print("-" * 70)
try:
    from agents.workflow import agent_workflow
    
    test_prompt = "Create a simple Python hello world script"
    print(f"   Prompt: {test_prompt}")
    print("   Running agent workflow (this may take 30-60 seconds)...")
    
    result = agent_workflow.run(test_prompt)
    
    print(f"   Result keys: {list(result.keys())}")
    
    generated_files = result.get("generated_files", [])
    print(f"   Generated files: {len(generated_files)}")
    
    if generated_files:
        print("   ✅ Agent workflow working!")
        for i, file in enumerate(generated_files[:3]):  # Show first 3
            print(f"      - {file.get('path', 'unknown')}")
    else:
        print("   ⚠️  No files generated")
        print(f"   Full result: {result}")
    
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()

print()

# Test 4: Test Database
print("4️⃣  Testing Database...")
print("-" * 70)
try:
    from database.connection import SessionLocal
    from database.models import Project
    
    db = SessionLocal()
    
    # Count projects
    project_count = db.query(Project).count()
    print(f"   Projects in database: {project_count}")
    
    # List recent projects
    if project_count > 0:
        recent_projects = db.query(Project).order_by(Project.created_at.desc()).limit(3).all()
        print(f"   Recent projects:")
        for p in recent_projects:
            print(f"      - {p.name} (Status: {p.status})")
    
    db.close()
    print("   ✅ Database working!")
    
except Exception as e:
    print(f"   ❌ Error: {e}")

print()

# Test 5: Backend API
print("5️⃣  Testing Backend API...")
print("-" * 70)
try:
    import requests
    
    # Check health endpoint
    response = requests.get("http://localhost:8000/health", timeout=5)
    
    if response.status_code == 200:
        data = response.json()
        print(f"   Status: {data.get('status')}")
        print(f"   Ollama Connected: {data.get('ollama_connected')}")
        print(f"   Database Connected: {data.get('database_connected')}")
        print("   ✅ Backend API working!")
    else:
        print(f"   ⚠️  Status code: {response.status_code}")
    
except requests.exceptions.ConnectionError:
    print("   ⚠️  Backend not running")
    print("   Start it: python run_backend.py")
except Exception as e:
    print(f"   ❌ Error: {e}")

print()

# Summary
print("="*70)
print("  TEST SUMMARY")
print("="*70)
print()
print("If all tests pass, your platform is ready to use!")
print()
print("If any tests failed:")
print("  1. Make sure Ollama is running: ollama serve")
print("  2. Pull models: ollama pull llama3.1 && ollama pull mistral")
print("  3. Start backend: python run_backend.py")
print("  4. Check logs above for specific errors")
print()
print("="*70)
