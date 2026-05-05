"""
Advanced Configuration & Deployment Guide for AgentBoard
"""

# ENVIRONMENT VARIABLES REFERENCE
# ================================

# Core Identity
OPENAI_API_KEY = "sk-..."  # Required: Your OpenAI API key

# LLM Selection
MODEL = "gpt-4"  # Options: gpt-4, gpt-3.5-turbo, gpt-4-turbo-preview
TEMPERATURE = 0.7  # 0=deterministic, 1=creative, for research 0.5-0.7 recommended
MAX_TOKENS = 4096  # Maximum tokens per response

# Server Configuration
BACKEND_HOST = "0.0.0.0"  # Listen on all interfaces (Docker: 0.0.0.0, Local: 127.0.0.1)
BACKEND_PORT = 8000  # Change if port conflicts
FRONTEND_PORT = 3000  # React dev server port

# LangSmith Integration (Optional but Recommended)
LANGSMITH_API_KEY = ""  # Get from https://smith.langchain.com
LANGSMITH_PROJECT = "agentboard"  # Project name in LangSmith
ENABLE_LANGSMITH = False  # Set True after adding API key

# Agent Configuration
WEB_SEARCH_TIMEOUT = 10  # Timeout for web search operations (seconds)
MAX_SEARCH_RESULTS = 5  # Number of search results to process


# DEPLOYMENT SCENARIOS
# =====================

# SCENARIO 1: Local Development
# ============================
# Setup:
# 1. python -m venv venv && venv\Scripts\activate
# 2. pip install -r backend/requirements.txt
# 3. npm install (in frontend/)
# 4. Set OPENAI_API_KEY in .env
# 5. Run backend: python -m uvicorn app.main:app --reload
# 6. Run frontend: npm start
# Access: http://localhost:3000


# SCENARIO 2: Docker Local
# ========================
# docker-compose up --build
# Access: http://localhost:3000
# Backend: http://localhost:8000


# SCENARIO 3: Cloud Deployment (AWS, GCP, Azure)
# ===============================================
# 1. Push to container registry (ECR, GCR, ACR)
# 2. Deploy using managed services:
#    - AWS: ECS + ALB
#    - GCP: Cloud Run
#    - Azure: App Service + Container Registry
# 3. Use environment variables or secrets manager
# 4. Set BACKEND_HOST = 0.0.0.0
# 5. Configure CORS if frontend/backend on different domains


# PERFORMANCE TUNING
# ===================

# For High Throughput (>100 concurrent connections):
# 1. Scale workers: uvicorn app.main:app --workers 4
# 2. Increase WebSocket buffer: in routes.py adjust buffer_size
# 3. Use Redis for session management (future enhancement)

# For Cost Optimization:
# - Switch to gpt-3.5-turbo (10x cheaper than GPT-4)
# - Update MAX_TOKENS to 2048 for shorter responses
# - Implement result caching to avoid duplicate research

# For Security:
# - Use environment variables for all secrets
# - Enable HTTPS/WSS in production
# - Add authentication to WebSocket endpoint
# - Implement rate limiting on /research endpoint


# MONITORING & DEBUGGING
# =======================

# Enable detailed logging:
# Set in app/main.py: logging.basicConfig(level=logging.DEBUG)

# Monitor with LangSmith:
# ENABLE_LANGSMITH=true + LANGSMITH_API_KEY set
# View traces at: https://smith.langchain.com

# Check health:
# curl http://localhost:8000/health

# Monitor WebSocket:
# Browser DevTools → Network → WS tab


# EXTENDING THE SYSTEM
# =====================

# Add New Tools:
# 1. Create function in backend/app/agents/tools.py
# 2. Decorate with @tool
# 3. Add to agent's self.tools dict

# Add New Agents:
# 1. Create class in backend/app/agents/your_agent.py
# 2. Define workflow in _build_workflow()
# 3. Expose via API route

# Add Dashboard Panels:
# 1. Create component in frontend/src/components/
# 2. Add CSS in frontend/src/styles/
# 3. Import and use in Dashboard.js


# TROUBLESHOOTING REFERENCE
# ===========================

# "ModuleNotFoundError: No module named 'langchain'"
# → pip install -r backend/requirements.txt

# "WebSocket connection failed"
# → Check backend is running: curl http://localhost:8000/health
# → Check firewall allows port 8000

# "OpenAI API error: Invalid API key"
# → Verify key starts with "sk-"
# → Check for trailing spaces in .env
# → Test: curl https://api.openai.com/v1/models -H "Authorization: Bearer $KEY"

# "Port 8000 already in use"
# → Find process: lsof -i :8000 (macOS/Linux) or netstat -ano | findstr :8000 (Windows)
# → Kill: kill -9 <PID> or taskkill /PID <PID> /F
# → Or change BACKEND_PORT in .env

# "npm ERR! missing script: start"
# → npm install in frontend/ directory

# React showing blank page
# → Check browser console (F12 → Console)
# → Check WebSocket connection: browser console → type ws
# → Ensure backend is accessible


# PRODUCTION CHECKLIST
# ======================

# Before deploying to production:
# ✓ Set real OpenAI API key with spending limits
# ✓ Enable LANGSMITH for deep observability
# ✓ Add authentication to WebSocket endpoint
# ✓ Set BACKEND_HOST = 0.0.0.0 (for Docker)
# ✓ Configure CORS origins (not "*")
# ✓ Set up SSL/TLS certificates
# ✓ Implement rate limiting
# ✓ Add comprehensive error logging
# ✓ Set up monitoring & alerts
# ✓ Test with expected load
# ✓ Have rollback plan ready
# ✓ Document API & deployment procedures


# SCALING STRATEGY
# =================

# Phase 1 (0-100 users): Single instance
# - Docker container on small VM
# - Monitor from LangSmith
# - Cache results in memory

# Phase 2 (100-1000 users): Horizontal scaling
# - Run multiple backend instances
# - Load balancer (nginx, AWS ALB)
# - Redis for shared session state
# - PostgreSQL for persistent storage

# Phase 3 (1000+ users): Enterprise setup
# - Kubernetes (EKS, GKE, AKS)
# - Distributed cache (Redis cluster)
# - Message queue (RabbitMQ, Kafka)
# - Separate agent workers from API
# - Advanced observability (DataDog, New Relic)


# COST ESTIMATION (Monthly)
# ==========================

# Development:
# - OpenAI: ~$10-30 (light testing)
# - Infrastructure: Free (local) → $10-20 (small cloud VM)

# Production (1000 MAU):
# - OpenAI: ~$500-1000 (GPT-4) or $50-100 (GPT-3.5-turbo)
# - Infrastructure: $50-200 (depending on cloud provider)
# - LangSmith: Free tier or $20-100/month (Pro)

# Optimization tip:
# Use GPT-3.5-turbo for non-critical research
# Use GPT-4 only when accuracy is critical
# Implement caching to avoid duplicate research


print("AgentBoard Configuration Reference loaded!")
print("See DEPLOYMENT_CONFIG.py for detailed setup instructions")
