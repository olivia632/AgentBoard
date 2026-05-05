# AgentBoard Setup Guide

Quick reference for getting AgentBoard running.

## 🟢 Quick Start (5 minutes)

### Step 1: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Create or copy your API key
3. Paste into `.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

### Step 2: Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

✅ Backend running at: http://localhost:8000

### Step 3: Frontend (New Terminal)

```bash
cd frontend
npm install
npm start
```

✅ Frontend opens at: http://localhost:3000

### Step 4: Use It!

1. Enter a research topic
2. Click "Start Research"
3. Watch real-time agent execution
4. View metrics, thoughts, and events

## 🐳 Docker Quick Start

```bash
# Build and run everything
docker-compose up --build

# Access via:
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
```

## ⚙️ Configuration

Edit `.env` to customize:

```env
# Required
OPENAI_API_KEY=sk-your-key        # Get from https://platform.openai.com
MODEL=gpt-4                         # or gpt-3.5-turbo

# Optional - LangSmith Observability
LANGSMITH_API_KEY=                  # Get from https://smith.langchain.com
ENABLE_LANGSMITH=false

# Ports (if you need to change them)
BACKEND_PORT=8000
FRONTEND_PORT=3000
```

## 🧪 Testing

### Test Backend Health

```bash
curl http://localhost:8000/health
```

Should return:
```json
{"status":"healthy","timestamp":"...","version":"0.1.0"}
```

### Test API Docs

Open: http://localhost:8000/docs

### View Real-Time Events

Open browser DevTools (F12) → Console, run:

```javascript
const ws = new WebSocket('ws://localhost:8000/ws/test_client');
ws.onmessage = (e) => console.log(JSON.parse(e.data));
ws.onopen = () => ws.send(JSON.stringify({
  type: 'research_request',
  topic: 'AI trends',
  research_type: 'competitive'
}));
```

## 🔑 Need API Keys?

### OpenAI

1. Go to: https://platform.openai.com/signup
2. Create account / login
3. Go to API keys: https://platform.openai.com/api-keys
4. Create new secret key
5. Copy and paste into `.env`

Cost estimate:
- GPT-4: ~$0.03-0.06 per research query
- Trials: ~$5 free credits

### LangSmith (Optional)

1. Go to: https://smith.langchain.com/signup
2. Create free account
3. Go to Settings → API keys
4. Copy API key
5. Add to `.env` and set `ENABLE_LANGSMITH=true`

## 🐛 Common Issues

| Issue | Fix |
|-------|-----|
| "Invalid API key" | Check your OpenAI key in `.env` |
| "Connection refused" | Backend not running on port 8000 |
| "Module not found" | Run `pip install -r requirements.txt` |
| "npm not found" | Install Node.js from nodejs.org |
| Port already in use | Change port in `.env` |

## 📱 Architecture at a Glance

```
User → React Dashboard (Port 3000)
   ↓ WebSocket
   → FastAPI Backend (Port 8000)
       ↓
       → LangGraph Research Agent
           ↓
           → OpenAI LLM (GPT-4)
           ↓
           → Tools (Search, Analysis, etc.)
```

## 🧬 What's Inside

### Backend
- FastAPI server with async/await
- LangGraph agent orchestrator
- WebSocket real-time streaming
- Tool framework (web search, analysis, etc.)

### Frontend
- React 18 dashboard
- Real-time WebSocket listener
- Event timeline with expandable details
- Metrics visualization (tokens, latency)

### Agents
- **Research Agent**: Competitive intelligence, market analysis
- **Extensible**: Add code review, documentation, or custom agents

## 📊 Example Use Cases

1. **Competitive Research**: "Analyze AI startup landscape in 2024"
2. **Market Analysis**: "What are enterprise AI adoption trends?"
3. **Technology Research**: "Compare vector databases for production"
4. **Risk Assessment**: "What are regulatory risks in AI compliance?"

## 🎯 Next Steps

After setup works:
1. ✅ Try different research topics
2. ✅ Check LangSmith traces (if enabled)
3. ✅ Customize tools in `backend/app/agents/tools.py`
4. ✅ Add new agent types
5. ✅ Extend dashboard with new visualizations

## 💡 Pro Tips

- **Real Web Search**: Replace mock search_web tool with real API (SerpAPI, Google)
- **LangSmith Traces**: Enable to see exactly what the agent is doing
- **Custom Tools**: Add your own tools to extend agent capabilities
- **Volume**: For heavy use, consider GPT-3.5-turbo for cost savings

## 🆘 Get Help

1. Check logs in terminal where backend runs
2. Open browser console (F12 → Console tab)
3. Review README.md for troubleshooting
4. Verify `.env` configuration

---

**Ready? Start with:**

```bash
# Terminal 1
cd backend && python -m uvicorn app.main:app --reload

# Terminal 2
cd frontend && npm start
```

Visit http://localhost:3000 and start researching! 🚀
