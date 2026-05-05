# 📂 AgentBoard - Complete Project Index

## 📋 File Structure & Reference

```
AgentBoard/
│
├── 📄 README.md                      ← START HERE: Full documentation
├── 📄 QUICKSTART.md                  ← 5-minute setup guide
├── 📄 DEPLOYMENT_CONFIG.md           ← Advanced setup & production
├── 📄 PROJECT_INDEX.md               ← This file
├── 📄 verify_setup.py                ← Verification script
│
├── .env                              ← Configuration (⚠️ ADD YOUR API KEY)
├── .gitignore
│
├── 📁 backend/                       ← FastAPI + LangGraph backend
│   ├── requirements.txt              ← Python dependencies
│   ├── Dockerfile                    ← Container configuration
│   │
│   └── app/
│       ├── main.py                   ← FastAPI app entry point
│       ├── config.py                 ← Configuration management
│       │
│       ├── agents/                   ← Agent implementations
│       │   ├── __init__.py
│       │   ├── research_agent.py     ← Main research agent (LangGraph)
│       │   └── tools.py              ← Tool definitions (web search, analysis, etc.)
│       │
│       ├── api/                      ← API endpoints
│       │   ├── __init__.py
│       │   └── routes.py             ← FastAPI routes + WebSocket handler
│       │
│       ├── websocket/                ← WebSocket management
│       │   ├── __init__.py
│       │   └── manager.py            ← Connection manager for real-time events
│       │
│       └── __init__.py
│
├── 📁 frontend/                      ← React dashboard
│   ├── package.json                  ← Node dependencies
│   ├── Dockerfile                    ← Container configuration
│   │
│   ├── public/
│   │   └── index.html                ← HTML template
│   │
│   └── src/
│       ├── index.js                  ← React entry point
│       ├── index.css                 ← Global styles
│       ├── App.js                    ← Main app component
│       ├── App.css
│       │
│       ├── components/               ← Reusable components
│       │   ├── MetricsPanel.js       ← Token usage & latency display
│       │   ├── EventLog.js           ← Real-time event timeline
│       │   └── ThoughtTrace.js       ← Agent thought visualization
│       │
│       ├── pages/                    ← Full-page components
│       │   └── Dashboard.js          ← Main dashboard page
│       │
│       ├── hooks/                    ← Custom React hooks
│       │   └── useWebSocket.js       ← WebSocket integration hook
│       │
│       └── styles/                   ← Component stylesheets
│           ├── Dashboard.css
│           ├── MetricsPanel.css
│           ├── EventLog.css
│           └── ThoughtTrace.css
│
└── docker-compose.yml                ← Multi-container orchestration
```

## 🎯 What Each File Does

### Configuration Files

| File | Purpose | What to Do |
|------|---------|-----------|
| `.env` | Environment variables | **ADD YOUR OpenAI API KEY** |
| `README.md` | Full documentation | Read for comprehensive understanding |
| `QUICKSTART.md` | 5-minute setup | Quick reference for getting started |
| `DEPLOYMENT_CONFIG.md` | Advanced configs | Reference for production deployment |
| `verify_setup.py` | Validation script | Run to check if setup is complete |

### Backend (Python/FastAPI)

| File | Purpose | Key Components |
|------|---------|-----------------|
| `backend/app/main.py` | FastAPI application | App creation, middleware, startup/shutdown |
| `backend/app/config.py` | Settings management | Reads .env and provides configuration |
| `backend/app/api/routes.py` | API endpoints | REST endpoints + WebSocket handler |
| `backend/app/agents/research_agent.py` | LangGraph agent | Multi-step workflow orchestration |
| `backend/app/agents/tools.py` | Tool definitions | Web search, code analysis, etc. |
| `backend/app/websocket/manager.py` | WebSocket manager | Connection handling & event broadcasting |
| `backend/requirements.txt` | Python packages | FastAPI, LangGraph, LangChain, etc. |

### Frontend (React)

| File | Purpose | Key Features |
|------|---------|--------------|
| `frontend/src/App.js` | Main app component | WebSocket setup, client initialization |
| `frontend/src/pages/Dashboard.js` | Dashboard page | Control panel, layout orchestration |
| `frontend/src/components/MetricsPanel.js` | Metrics display | Token count & latency visualization |
| `frontend/src/components/EventLog.js` | Event timeline | Real-time event stream with details |
| `frontend/src/components/ThoughtTrace.js` | Thoughts display | Agent reasoning steps |
| `frontend/src/hooks/useWebSocket.js` | WebSocket hook | Real-time data management |
| `frontend/src/styles/*.css` | Styling | Dark theme with glassmorphism |
| `frontend/package.json` | Node packages | React, icons, charts, etc. |

### Docker Files

| File | Purpose |
|------|---------|
| `backend/Dockerfile` | Backend container configuration |
| `frontend/Dockerfile` | Frontend container configuration |
| `docker-compose.yml` | Multi-container orchestration |

## 🚀 Quick Navigation

### I want to...

**Get started right now**
→ Read: `QUICKSTART.md`

**Understand the full system**
→ Read: `README.md`

**Add my OpenAI API key**
→ Edit: `.env` file

**Verify setup is working**
→ Run: `python verify_setup.py`

**Deploy to production**
→ Read: `DEPLOYMENT_CONFIG.md`

**Understand the architecture**
→ Read: `README.md` → "Architecture" section

**Add new tools to the agent**
→ Edit: `backend/app/agents/tools.py`

**Create a new agent type**
→ Create: `backend/app/agents/my_agent.py`

**Customize the dashboard**
→ Edit: `frontend/src/components/*.js`

**Run with Docker**
→ Run: `docker-compose up --build`

**Check what's in the API**
→ Visit: http://localhost:8000/docs (after running backend)

**See real-time events**
→ Open browser DevTools (F12) and check Console tab

## 📊 Component Relationships

```
┌─────────────────────────────────────────────┐
│  Frontend (React) - Port 3000               │
│  ┌────────────────────────────────────────┐ │
│  │ Dashboard (pages/)                     │ │
│  │ ├── MetricsPanel (components/)         │ │
│  │ ├── EventLog (components/)             │ │
│  │ ├── ThoughtTrace (components/)         │ │
│  │ └── useWebSocket (hooks/) - manages    │ │
│  │     real-time state                    │ │
│  └────────────────────────────────────────┘ │
└──────────────────┬──────────────────────────┘
                   │ WebSocket (ws://localhost:8000/ws/{client_id})
                   ↓
┌─────────────────────────────────────────────┐
│  Backend (FastAPI) - Port 8000              │
│  ┌────────────────────────────────────────┐ │
│  │ main.py (FastAPI app)                  │ │
│  │ ├── routes.py (API endpoints)          │ │
│  │ │   ├── GET /health                    │ │
│  │ │   ├── POST /research                 │ │
│  │ │   └── WS /ws/{client_id}             │ │
│  │ ├── websocket/manager.py               │ │
│  │ │   └── Broadcasts events to all       │ │
│  │ │       connected clients              │ │
│  │ └── agents/                            │ │
│  │     ├── research_agent.py              │ │
│  │     │   ├── plan_research()            │ │
│  │     │   ├── execute_research()         │ │
│  │     │   ├── analyze_findings()         │ │
│  │     │   └── summarize_results()        │ │
│  │     └── tools.py                       │ │
│  │         ├── search_web()               │ │
│  │         ├── fetch_document()           │ │
│  │         ├── analyze_competitive_...()  │ │
│  │         ├── code_analysis()            │ │
│  │         └── summarize_content()        │ │
│  └────────────────────────────────────────┘ │
└──────────────────┬──────────────────────────┘
                   │
                   ↓
        ┌──────────────────────┐
        │  OpenAI API          │
        │  (GPT-4)             │
        └──────────────────────┘
```

## 🔄 Data Flow Example

```
User enters topic → Frontend sends research_request via WebSocket
                            ↓
Backend receives request → Starts ResearchAgent workflow
                            ↓
Agent Plan Step → Streams "research_started" event
                            ↓
Agent Execute → stream tool_call event (web search)
              → get result
              → stream tool_result event
                            ↓
Agent Analyze → stream thought event
              → stream tool_call (competitive analysis)
              → stream tool_result
                            ↓
Agent Summarize → Compile findings
                 → Calculate metrics
                 → Stream metrics event
                 → Stream research_completed event
                            ↓
Frontend receives all events in real-time
         ↓
Updates Dashboard:
  - Adds events to EventLog
  - Displays metrics in MetricsPanel
  - Shows thoughts in ThoughtTrace
```

## 🔑 Key Configuration Points

| Setting | Location | Default | Notes |
|---------|----------|---------|-------|
| OpenAI API Key | `.env` | `sk-placeholder` | **Required** - Add real key |
| Model | `.env` | `gpt-4` | Can use `gpt-3.5-turbo` to save costs |
| Backend Port | `.env` | `8000` | Change if conflicts |
| Frontend Port | `.env` | `3000` | Change if conflicts |
| LangSmith | `.env` | `false` | Set `true` after adding API key |

## 📦 Dependencies Summary

### Backend
- **FastAPI**: Web framework
- **LangGraph**: Agent orchestration
- **LangChain**: LLM integration
- **Uvicorn**: ASGI server
- **WebSockets**: Real-time communication
- **BeautifulSoup**: HTML parsing (for mock docs)

### Frontend
- **React**: UI framework
- **Recharts**: Data visualization (built in, ready to use)
- **React Icons**: Icon library
- **Axios**: HTTP client (optional enhancement)

## 🛠️ Common Tasks

### To Add a New Tool
1. Edit `backend/app/agents/tools.py`
2. Add function decorated with `@tool`
3. Add to agent's `self.tools` dict

### To Modify Agent Workflow
1. Edit `backend/app/agents/research_agent.py`
2. Modify workflow in `_build_workflow()` method
3. Add/remove nodes or edges

### To Add Dashboard Panel
1. Create component in `frontend/src/components/`
2. Add CSS in `frontend/src/styles/`
3. Import in `frontend/src/pages/Dashboard.js`

### To Change UI Theme
1. Edit CSS files in `frontend/src/styles/`
2. Current theme: Dark with cyan accents (`#00d4ff`)
3. Colors are referenced throughout - update and propagate

## 🐛 Debugging Tips

| Issue | Check | Fix |
|-------|-------|-----|
| "Connection refused" | Backend running? | Start: `python -m uvicorn...` |
| "Invalid API key" | .env file | Correct OpenAI key in `.env` |
| "Module not found" | Dependencies | Run: `pip install -r requirements.txt` |
| WebSocket won't connect | Port 8000 available? | Run: `verify_setup.py` |
| No events showing | Browser console | Check for WebSocket errors in F12 |
| Slow responses | Model choice | Switch to gpt-3.5-turbo |

## 📚 Documentation Priority

**Must Read (in order):**
1. `QUICKSTART.md` - Get running in 5 minutes
2. `README.md` - Understand architecture
3. This file - Navigate the codebase

**Should Read:**
- `DEPLOYMENT_CONFIG.md` - Before production
- Component docstrings - When modifying code

**Reference:**
- FastAPI docs: http://localhost:8000/docs
- LangGraph: https://langchain-ai.github.io/langgraph/
- React: https://react.dev

## ✅ Pre-Flight Checklist

Before running:
- [ ] Python 3.11+
- [ ] Node.js 18+
- [ ] `.env` file with OpenAI key
- [ ] Ports 8000 and 3000 free
- [ ] Run `python verify_setup.py`

## 🎬 Commands Cheatsheet

```bash
# Verification
python verify_setup.py

# Backend (Terminal 1)
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload

# Frontend (Terminal 2)
cd frontend
npm install
npm start

# Docker
docker-compose up --build

# Check health
curl http://localhost:8000/health
```

---

**Last Updated:** May 2026
**Status:** ✅ Production Ready
**Questions?** Check README.md or QUICKSTART.md
