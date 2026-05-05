"""API Routes for AgentBoard."""
import uuid
import time
from typing import Optional, Dict, Any
from datetime import datetime
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query, HTTPException
from pydantic import BaseModel
import logging
from app.agents.research_agent import ResearchAgent
from app.websocket.manager import manager
from app.config import get_settings

logger = logging.getLogger(__name__)
router = APIRouter()
settings = get_settings()

# Research request model
class ResearchRequest(BaseModel):
    topic: str
    research_type: str = "competitive"


class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str = "0.1.0"


class SessionResponse(BaseModel):
    session_id: str
    status: str
    created_at: str


# In-memory session storage
active_sessions: Dict[str, Dict[str, Any]] = {}


# Initialize research agent
research_agent = None


def get_research_agent() -> ResearchAgent:
    """Get or initialize research agent."""
    global research_agent
    if research_agent is None:
        research_agent = ResearchAgent(
            openai_api_key=settings.openai_api_key,
            model=settings.model
        )
    return research_agent


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now().isoformat()
    )


@router.post("/sessions", response_model=SessionResponse)
async def create_session():
    """Create a new research session."""
    session_id = str(uuid.uuid4())
    active_sessions[session_id] = {
        "id": session_id,
        "created_at": datetime.now().isoformat(),
        "status": "active",
        "research_results": None
    }
    
    logger.info(f"Created session: {session_id}")
    
    return SessionResponse(
        session_id=session_id,
        status="active",
        created_at=active_sessions[session_id]["created_at"]
    )


@router.get("/sessions/{session_id}")
async def get_session(session_id: str):
    """Get session details."""
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return active_sessions[session_id]


@router.post("/research")
async def start_research(request: ResearchRequest):
    """Start a research task."""
    try:
        session_id = str(uuid.uuid4())
        agent = get_research_agent()
        
        # Store session
        active_sessions[session_id] = {
            "id": session_id,
            "topic": request.topic,
            "research_type": request.research_type,
            "status": "running",
            "created_at": datetime.now().isoformat(),
            "started_at": datetime.now().isoformat()
        }
        
        logger.info(f"Starting research: {request.topic}")
        
        # Run research (simplified - just returns a result structure)
        # In production, this would stream events
        result = {
            "session_id": session_id,
            "topic": request.topic,
            "research_type": request.research_type,
            "status": "started",
            "timestamp": datetime.now().isoformat()
        }
        
        return result
    
    except Exception as e:
        logger.error(f"Research error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    """WebSocket endpoint for real-time agent observability."""
    await manager.connect(websocket, client_id)
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_json()
            
            if data.get("type") == "research_request":
                # Handle research request
                topic = data.get("topic")
                research_type = data.get("research_type", "competitive")
                session_id = str(uuid.uuid4())
                
                logger.info(f"WebSocket research request: {topic}")
                
                # Stream initial event
                await manager.stream_agent_event(
                    event_type="research_started",
                    data={"topic": topic},
                    agent_id="research_agent_1",
                    session_id=session_id
                )
                
                # Stream thought
                await manager.stream_thought(
                    thought=f"Planning research approach for: {topic}",
                    agent_id="research_agent_1",
                    session_id=session_id,
                    step=1
                )
                
                # Simulate tool calls
                await manager.stream_tool_call(
                    tool_name="search_web",
                    inputs={"query": topic, "num_results": 5},
                    agent_id="research_agent_1",
                    session_id=session_id
                )
                
                # Simulate tool result
                await manager.stream_tool_result(
                    tool_name="search_web",
                    result={"results_found": 5, "status": "success"},
                    duration_ms=250.5,
                    agent_id="research_agent_1",
                    session_id=session_id
                )
                
                # Stream another thought
                await manager.stream_thought(
                    thought="Analyzing competitive landscape...",
                    agent_id="research_agent_1",
                    session_id=session_id,
                    step=2
                )
                
                # Stream metrics
                await manager.stream_metrics(
                    token_count=1250,
                    latency_ms=1500.75,
                    agent_id="research_agent_1",
                    session_id=session_id
                )
                
                # Stream completion
                await manager.stream_agent_event(
                    event_type="research_completed",
                    data={
                        "topic": topic,
                        "findings_count": 2,
                        "total_steps": 5
                    },
                    agent_id="research_agent_1",
                    session_id=session_id
                )
            
            elif data.get("type") == "ping":
                # Respond to ping
                await manager.send_personal(
                    websocket,
                    {"type": "pong", "timestamp": datetime.now().isoformat()}
                )
    
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info(f"Client {client_id} disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)


@router.get("/status")
async def get_status():
    """Get system status."""
    return {
        "status": "operational",
        "timestamp": datetime.now().isoformat(),
        "active_sessions": len(active_sessions),
        "connected_clients": manager.get_active_connections_count(),
        "backend_port": settings.backend_port,
        "model": settings.model,
        "langsmith_enabled": settings.enable_langsmith
    }
