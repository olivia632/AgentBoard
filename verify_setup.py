#!/usr/bin/env python3
"""
AgentBoard setup verification script.
Tests all components before running.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_check(text, passed):
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status} | {text}")
    return passed

def check_python():
    """Check Python version and packages."""
    print_header("Python Environment Check")
    
    # Check Python version
    version = sys.version_info
    passed = version.major == 3 and version.minor >= 11
    print_check(f"Python {version.major}.{version.minor}.{version.micro}", passed)
    
    if not passed:
        print("   → Python 3.11 or higher required")
        return False
    
    # Check if pip is available
    try:
        subprocess.run(["pip", "--version"], capture_output=True, check=True)
        print_check("pip available", True)
    except:
        print_check("pip available", False)
        return False
    
    return True

def check_node():
    """Check Node.js installation."""
    print_header("Node.js Check")
    
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True, check=True)
        version = result.stdout.strip()
        print_check(f"Node.js {version}", True)
        
        result = subprocess.run(["npm", "--version"], capture_output=True, text=True, check=True)
        version = result.stdout.strip()
        print_check(f"npm {version}", True)
        return True
    except:
        print_check("Node.js installed", False)
        print("   → Download from https://nodejs.org")
        return False

def check_env_file():
    """Check .env file configuration."""
    print_header("Environment Configuration Check")
    
    env_path = Path(".env")
    if not env_path.exists():
        print_check(".env file exists", False)
        print("   → Create .env from template or copy from .env")
        return False
    
    print_check(".env file exists", True)
    
    # Check for required keys
    with open(env_path) as f:
        content = f.read()
    
    has_openai = "OPENAI_API_KEY" in content
    print_check("OPENAI_API_KEY configured", has_openai)
    
    if not has_openai:
        print("   → Add your OpenAI API key to .env")
        return False
    
    # Check if it's placeholder
    is_placeholder = "sk-placeholder" in content or content.count("=") > 0 and "sk-" not in content
    if is_placeholder:
        print("\n   ⚠️  WARNING: Using placeholder OpenAI key")
        print("   → Replace with real key from https://platform.openai.com/api-keys")
    
    return True

def check_directories():
    """Check project directory structure."""
    print_header("Project Structure Check")
    
    required_dirs = [
        "backend",
        "backend/app",
        "backend/app/agents",
        "backend/app/api",
        "frontend",
        "frontend/src",
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        exists = Path(dir_path).exists()
        print_check(f"Directory: {dir_path}", exists)
        all_exist = all_exist and exists
    
    return all_exist

def check_dependencies():
    """Check if dependencies are installable."""
    print_header("Dependency Check")
    
    # Check backend requirements
    req_file = Path("backend/requirements.txt")
    if req_file.exists():
        print_check(f"backend/requirements.txt exists", True)
    else:
        print_check(f"backend/requirements.txt exists", False)
        return False
    
    # Check frontend package.json
    pkg_file = Path("frontend/package.json")
    if pkg_file.exists():
        print_check(f"frontend/package.json exists", True)
    else:
        print_check(f"frontend/package.json exists", False)
        return False
    
    return True

def check_ports():
    """Check if required ports are available."""
    print_header("Port Availability Check")
    
    import socket
    
    ports = {
        8000: "Backend (FastAPI)",
        3000: "Frontend (React)",
    }
    
    all_available = True
    for port, service in ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        available = result != 0
        print_check(f"Port {port} available ({service})", available)
        all_available = all_available and available
        sock.close()
    
    return all_available

def show_next_steps():
    """Show next steps for getting started."""
    print_header("Next Steps")
    
    print("""
1. Install Python Dependencies:
   cd backend
   python -m venv venv
   venv\\Scripts\\activate  (Windows) or source venv/bin/activate (Mac/Linux)
   pip install -r requirements.txt

2. Install Node Dependencies:
   cd frontend
   npm install

3. Start Backend (Terminal 1):
   cd backend
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

4. Start Frontend (Terminal 2):
   cd frontend
   npm start

5. Open Dashboard:
   http://localhost:3000

6. (Optional) Enable LangSmith:
   - Get API key from https://smith.langchain.com
   - Add to .env: LANGSMITH_API_KEY=...
   - Set ENABLE_LANGSMITH=true

For Docker deployment:
   docker-compose up --build

For more details, see:
   - README.md (comprehensive guide)
   - QUICKSTART.md (5-minute setup)
   - DEPLOYMENT_CONFIG.md (advanced configuration)
    """)

def main():
    """Run all checks."""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "AgentBoard Setup Verification" + " "*15 + "║")
    print("╚" + "="*58 + "╝")
    
    checks = [
        ("Python Environment", check_python),
        ("Node.js", check_node),
        ("Environment File", check_env_file),
        ("Project Structure", check_directories),
        ("Dependencies", check_dependencies),
        ("Port Availability", check_ports),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ Error checking {name}: {e}")
            results.append((name, False))
    
    # Summary
    print_header("Summary")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅" if result else "❌"
        print(f"{status} {name}")
    
    print(f"\nTotal: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 All checks passed! Ready to get started!")
        show_next_steps()
        return 0
    else:
        print(f"\n⚠️  {total - passed} check(s) failed. Review above for details.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
