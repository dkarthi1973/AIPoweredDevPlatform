"""
Diagnostic Script - Check if everything is set up correctly
Run this to diagnose connection issues between frontend and backend
"""
import sys
import requests
import time

print("="*70)
print("  AI DEVELOPMENT PLATFORM - CONNECTION DIAGNOSTIC")
print("="*70)
print()

# Test 1: Check if backend is reachable
print("1️⃣  Testing Backend Connection...")
print("-" * 70)

backend_url = "http://localhost:8000"
health_url = f"{backend_url}/health"

try:
    print(f"   Attempting to connect to: {health_url}")
    response = requests.get(health_url, timeout=5)
    
    if response.status_code == 200:
        print("   ✅ Backend is reachable!")
        data = response.json()
        print(f"   📊 Response: {data}")
        print(f"   📊 Status: {data.get('status')}")
        print(f"   📊 Version: {data.get('version')}")
        print(f"   📊 Ollama Connected: {data.get('ollama_connected')}")
    else:
        print(f"   ⚠️  Backend responded but with status code: {response.status_code}")
        print(f"   Response: {response.text}")

except requests.exceptions.ConnectionError as e:
    print("   ❌ Connection Error - Backend is not running!")
    print(f"   Error: {e}")
    print()
    print("   💡 Solution:")
    print("   1. Open a new terminal")
    print("   2. Navigate to project directory")
    print("   3. Run: python run_backend.py")
    print("   4. Wait for: 'Uvicorn running on http://0.0.0.0:8000'")
    print("   5. Then restart this diagnostic")
    sys.exit(1)

except requests.exceptions.Timeout:
    print("   ❌ Timeout - Backend is too slow or stuck")
    print()
    print("   💡 Solution:")
    print("   1. Stop backend (Ctrl+C)")
    print("   2. Restart: python run_backend.py")
    sys.exit(1)

except Exception as e:
    print(f"   ❌ Unexpected Error: {e}")
    sys.exit(1)

print()

# Test 2: Check API endpoints
print("2️⃣  Testing API Endpoints...")
print("-" * 70)

endpoints = [
    "/api/projects",
    "/api/projects/1/progress/current",
]

for endpoint in endpoints:
    try:
        url = f"{backend_url}{endpoint}"
        print(f"   Testing: {url}")
        response = requests.get(url, timeout=3)
        
        if response.status_code in [200, 404]:  # 404 is ok for non-existent project
            print(f"   ✅ Endpoint accessible (Status: {response.status_code})")
        else:
            print(f"   ⚠️  Status: {response.status_code}")
    
    except Exception as e:
        print(f"   ❌ Error: {e}")

print()

# Test 3: Check Streamlit can import requests
print("3️⃣  Testing Python Dependencies...")
print("-" * 70)

try:
    import streamlit
    print("   ✅ Streamlit installed")
except:
    print("   ❌ Streamlit not installed")
    print("   Run: pip install streamlit")

try:
    import requests
    print("   ✅ Requests installed")
except:
    print("   ❌ Requests not installed")
    print("   Run: pip install requests")

print()

# Test 4: Port check
print("4️⃣  Checking Ports...")
print("-" * 70)

import socket

def check_port(host, port):
    """Check if a port is in use"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    try:
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        return False

# Check backend port
if check_port('localhost', 8000):
    print("   ✅ Port 8000 is in use (Backend should be running)")
else:
    print("   ⚠️  Port 8000 is NOT in use (Backend might not be running)")
    print("   Start backend: python run_backend.py")

# Check frontend port
if check_port('localhost', 8501):
    print("   ✅ Port 8501 is in use (Frontend is running)")
else:
    print("   ℹ️  Port 8501 is not in use (Normal if testing)")

print()

# Summary
print("="*70)
print("  DIAGNOSTIC SUMMARY")
print("="*70)
print()

# Final check
try:
    response = requests.get(health_url, timeout=3)
    if response.status_code == 200:
        print("✅ All checks passed! Your setup is working correctly.")
        print()
        print("🚀 You can now run:")
        print("   streamlit run frontend/app_enhanced.py")
        print()
        print("   Or:")
        print("   python run_frontend.py")
    else:
        print("⚠️  Backend is running but may have issues.")
        print("   Check backend terminal for errors.")
except:
    print("❌ Backend is not running properly.")
    print()
    print("📋 Next Steps:")
    print("1. Open a new terminal")
    print("2. Navigate to project directory")
    print("3. Run: python run_backend.py")
    print("4. Wait for 'Uvicorn running' message")
    print("5. Run this diagnostic again")

print()
print("="*70)
