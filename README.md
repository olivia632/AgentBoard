# 🚀 AgentBoard - Multi-Agent Orchestration with Live Observability

A production-grade multi-agent system with a real-time dashboard for observing agent thought traces, tool calls, token usage, and per-step latency. Built with LangGraph, FastAPI, WebSocket, React, and Docker.

## 📊 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Dashboard                          │
│        Real-time Observability & Control Interface           │
└────────────────────┬────────────────────────────────────────┘
                     │ WebSocket
                     ↓
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Backend                           │
│  ┌──────────────────┬──────────────────┬───────────────┐   │
│  │   LangGraph      │   WebSocket      │  Research     │   │
│  │   Orchestrator   │   Manager        │  Agent        │   │
│  └──────────────────┴──────────────────┴───────────────┘   │
└────────────┬────────────────────────────────────────────────┘
             │
      ┌──────┴──────┬──────────┬──────────┐
      ↓             ↓          ↓          ↓
  Web Search   LangSmith  Code Analysis  Summarize
   (Tools)    (Optional)    (Tools)      (Tools)
```

## 🎯 Features

- **🤖 Multi-Agent System**: Research agent for competitive intelligence with memory
- **📡 Real-time WebSocket streaming**: Live agent thoughts, tool calls, and metrics
- **📊 Live Observable Dashboard**: 
  - Agent thought traces with step tracking
  - Tool execution logs with inputs/outputs
  - Token usage and latency metrics
  - Event timeline with expandable details
- **🔧 Tool Framework**: Web search, document analysis, competitive research, code review
- **🏗️ Production Architecture**: Async handlers, error recovery, connection management
- **🐳 Docker Ready**: Docker & docker-compose for easy deployment
- **⚡ LangSmith Integration**: Optional observability for agent traces (bring your own API key)

## 🛠️ Tech Stack

**Backend:**
- FastAPI 0.104.1
- LangGraph 0.0.40
- LangChain 0.1.20
- Uvicorn (ASGI server)
- WebSockets for real-time communication

**Frontend:**
- React 18.2
- Recharts for data visualization (ready to extend)
- React Icons for UI components
- Modern CSS with glassmorphism effects

**DevOps:**
- Docker & Docker Compose
- Python 3.11
- Node.js 18

## 📦 Project Structure

```
AgentBoard/
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── research_agent.py      # Research agent with LangGraph
│   │   │   ├── tools.py                # Tool definitions
│   │   │   └── __init__.py
│   │   ├── api/
│   │   │   ├── routes.py               # FastAPI routes & WebSocket handler
│   │   │   └── __init__.py
│   │   ├── websocket/
│   │   │   ├── manager.py              # WebSocket connection manager
│   │   │   └── __init__.py
│   │   ├── main.py                     # FastAPI app entry point
│   │   ├── config.py                   # Configuration management
│   │   └── __init__.py
│   ├── requirements.txt                # Python dependencies
│   └── Dockerfile                      # Backend container
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── MetricsPanel.js         # Token & latency display
│   │   │   ├── EventLog.js             # Event timeline
│   │   │   └── ThoughtTrace.js         # Agent thoughts
│   │   ├── pages/
│   │   │   └── Dashboard.js            # Main dashboard page
│   │   ├── hooks/
│   │   │   └── useWebSocket.js         # WebSocket integration
│   │   ├── styles/
│   │   │   ├── Dashboard.css
│   │   │   ├── MetricsPanel.css
│   │   │   ├── EventLog.css
│   │   │   └── ThoughtTrace.css
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   ├── public/
│   │   └── index.html
│   ├── package.json
│   ├── Dockerfile                      # Frontend container
│   └── .gitignore
├── docker-compose.yml                  # Multi-container orchestration
├── .env                                # Environment variables
└── README.md                           # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (optional, for containerized deployment)
- OpenAI API key (GPT-4 recommended)

### 1️⃣ Clone & Setup Directories

```bash
cd AgentBoard
```

### 2️⃣ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3️⃣ Add Your OpenAI API Key

Edit `.env` file in the root directory:

```env
OPENAI_API_KEY=sk-your-actual-key-here
LANGSMITH_API_KEY=        # Leave empty for now
LANGSMITH_PROJECT=agentboard
ENABLE_LANGSMITH=false

MODEL=gpt-4
TEMPERATURE=0.7
MAX_TOKENS=4096
```

### 4️⃣ Start Backend

```bash
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Backend will be available at: `http://localhost:8000`
API docs: `http://localhost:8000/docs`

### 5️⃣ Frontend Setup (New Terminal)

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will open at: `http://localhost:3000`

## 🎮 Using AgentBoard

1. **Open Dashboard**: Navigate to `http://localhost:3000`
2. **Enter Research Topic**: Type a topic (e.g., "AI startup competitive landscape")
3. **Select Research Type**:
   - Competitive Intelligence
   - Market Analysis
   - Technology Research
4. **Click "Start Research"**: Watch real-time agent execution
5. **Observe**:
   - Token usage and latency in metrics panel
   - Agent thoughts in thought trace
   - All events in the event log

### Example Topics

- "Competitive landscape of LLM companies 2024"
- "Python framework market analysis"
- "Emerging AI trends in enterprise software"
- "Cloud infrastructure pricing comparison"

## 📡 API Endpoints

### Health & Status

```bash
GET /health
GET /status
```

### Sessions

```bash
POST /sessions                    # Create new session
GET /sessions/{session_id}        # Get session details
```

### Research

```bash
POST /research
{
  "topic": "Your research topic",
  "research_type": "competitive"
}
```

### WebSocket

```
WS /ws/{client_id}

# Send research request:
{
  "type": "research_request",
  "topic": "Your topic",
  "research_type": "competitive"
}

# Receive events:
{
  "type": "agent_event|tool_call|tool_result|thought|metrics",
  "event_type": "...",
  "data": {...},
  "timestamp": "..."
}
```

## 🐳 Docker Deployment

### Option 1: Docker Compose (Recommended)

```bash
# Build and start all services
docker-compose up --build

# Backend: http://localhost:8000
# Frontend: http://localhost:3000
```

### Option 2: Individual Containers

```bash
# Build backend
cd backend
docker build -t agentboard-backend .
docker run -p 8000:8000 --env-file ../.env agentboard-backend

# Build frontend (in another terminal)
cd frontend
docker build -t agentboard-frontend .
docker run -p 3000:3000 agentboard-frontend
```

## 🔌 LangSmith Integration (Optional)

LangSmith provides deeper observability for agent traces. To enable:

1. Create free account at https://smith.langchain.com
2. Get your API key from Settings
3. Update `.env`:

```env
LANGSMITH_API_KEY=ls_your_key_here
LANGSMITH_PROJECT=agentboard
ENABLE_LANGSMITH=true
```

4. Restart backend
5. Agent traces will be visible in LangSmith dashboard

## 🛠️ Extending AgentBoard

### Adding New Tools

Edit `backend/app/agents/tools.py`:

```python
@tool
async def my_custom_tool(param: str) -> dict:
    """My custom agent tool."""
    return {"result": "..."}
```

Then use in your agent:

```python
self.tools = {
    "my_custom_tool": my_custom_tool,
    ...
}
```

### Adding New Agent Types

Create `backend/app/agents/code_review_agent.py`:

```python
class CodeReviewAgent:
    def __init__(self, openai_api_key: str):
        self.llm = ChatOpenAI(api_key=openai_api_key)
        self.workflow = self._build_workflow()
    
    def _build_workflow(self):
        # Define your agent logic
        pass
```

### Customizing Dashboard Panels

Edit `frontend/src/components/` to create new panels or modify existing ones.

## 🐛 Troubleshooting

### Backend Connection Issues

```bash
# Test backend is running
curl http://localhost:8000/health

# Check logs
# Look for errors in terminal where backend is running
```

### WebSocket Connection Failed

- Ensure backend is running on port 8000
- Check browser console for errors (F12 → Console)
- Verify `.env` has correct API key

### OpenAI API Errors

```
"Invalid API key" → Check OPENAI_API_KEY in .env
"Rate limit" → Wait a moment and retry
"Model not found" → Ensure using "gpt-4" or available model
```

### Port Already in Use

```bash
# Kill process on port 8000 (backend)
lsof -ti:8000 | xargs kill -9

# Kill process on port 3000 (frontend)
lsof -ti:3000 | xargs kill -9

# On Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

## 📚 Key Features Explained

### Research Agent

The `ResearchAgent` uses LangGraph to orchestrate a multi-step workflow:

1. **Planning** → Analyze the research topic and create plan
2. **Execution** → Run tools (web search, competitive analysis)
3. **Analysis** → Synthesize findings and extract insights
4. **Summarization** → Generate final report

Each step is observable in real-time through WebSocket events.

### WebSocket Event Types

| Event Type | Data | Purpose |
|-----------|------|---------|
| `agent_event` | Event type, data | Agent lifecycle (started, completed) |
| `tool_call` | Tool name, inputs | Tool invocation tracking |
| `tool_result` | Result, duration | Tool output & execution time |
| `thought` | Thought text, step | Agent reasoning trace |
| `metrics` | Token count, latency | Performance monitoring |

### Metrics Calculation

- **Token Count**: Estimated tokens used by LLM calls (actual from API if using LangSmith)
- **Latency**: Time from research start to completion
- **Tool Duration**: Individual tool execution time

## 🚦 Status Indicators

- **Connected** (blue): WebSocket connected to backend
- **Disconnected** (red): No connection to backend
- **Running**: Research agent actively processing

## 📝 License

MIT

## 🤝 Contributing

Contributions welcome! Areas for extension:

- [ ] Additional agent types (code review, documentation)
- [ ] More sophisticated tool implementations (real web search API)
- [ ] Advanced visualization (agent decision trees, tool dependencies)
- [ ] Multi-agent collaboration patterns
- [ ] Persistent result storage & browsing

## 📞 Support

If you encounter issues:

1. Check `.env` has correct API key
2. Verify backend is running (`http://localhost:8000/health`)
3. Check browser console for frontend errors
4. Review backend logs in terminal

## 🎓 Learning Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [WebSocket in React](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)
- [LangSmith Documentation](https://docs.smith.langchain.com/)

---

**Built with ❤️ for production-grade AI observability**
