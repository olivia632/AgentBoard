"""WebSocket connection manager for real-time agent observability."""
import json
import asyncio
from typing import Dict, Set, List, Optional, Any
from datetime import datetime
from fastapi import WebSocket
import logging

logger = logging.getLogger(__name__)


class ConnectionManager:
    """Manages WebSocket connections and broadcasts agent events."""
    
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
        self.connection_logs: Dict[str, List[Dict[str, Any]]] = {}
    
    async def connect(self, websocket: WebSocket, client_id: str):
        """Accept and register a WebSocket connection."""
        await websocket.accept()
        self.active_connections.add(websocket)
        if client_id not in self.connection_logs:
            self.connection_logs[client_id] = []
        
        logger.info(f"Client {client_id} connected. Total connections: {len(self.active_connections)}")
        
        # Send connection confirmation
        await websocket.send_json({
            "type": "connection",
            "status": "connected",
            "client_id": client_id,
            "timestamp": datetime.now().isoformat(),
            "total_connections": len(self.active_connections)
        })
    
    def disconnect(self, websocket: WebSocket):
        """Unregister a WebSocket connection."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"Client disconnected. Total connections: {len(self.active_connections)}")
    
    async def broadcast(self, message: Dict[str, Any], exclude: Optional[WebSocket] = None):
        """Broadcast a message to all connected clients."""
        disconnected_clients = []
        
        for connection in self.active_connections:
            try:
                if exclude is None or connection != exclude:
                    await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error broadcasting message: {e}")
                disconnected_clients.append(connection)
        
        # Clean up disconnected clients
        for client in disconnected_clients:
            self.disconnect(client)
    
    async def send_personal(self, websocket: WebSocket, message: Dict[str, Any]):
        """Send a message to a specific client."""
        try:
            await websocket.send_json(message)
        except Exception as e:
            logger.error(f"Error sending personal message: {e}")
            self.disconnect(websocket)
    
    async def stream_agent_event(
        self,
        event_type: str,
        data: Dict[str, Any],
        agent_id: str,
        session_id: str
    ):
        """Stream agent lifecycle events to all clients."""
        message = {
            "type": "agent_event",
            "event_type": event_type,
            "agent_id": agent_id,
            "session_id": session_id,
            "data": data,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    async def stream_tool_call(
        self,
        tool_name: str,
        inputs: Dict[str, Any],
        agent_id: str,
        session_id: str
    ):
        """Stream tool calls in real-time."""
        message = {
            "type": "tool_call",
            "tool_name": tool_name,
            "inputs": inputs,
            "agent_id": agent_id,
            "session_id": session_id,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    async def stream_tool_result(
        self,
        tool_name: str,
        result: Dict[str, Any],
        duration_ms: float,
        agent_id: str,
        session_id: str
    ):
        """Stream tool execution results."""
        message = {
            "type": "tool_result",
            "tool_name": tool_name,
            "result": result,
            "duration_ms": duration_ms,
            "agent_id": agent_id,
            "session_id": session_id,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    async def stream_thought(
        self,
        thought: str,
        agent_id: str,
        session_id: str,
        step: int
    ):
        """Stream agent thoughts/reasoning."""
        message = {
            "type": "thought",
            "thought": thought,
            "agent_id": agent_id,
            "session_id": session_id,
            "step": step,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    async def stream_metrics(
        self,
        token_count: int,
        latency_ms: float,
        agent_id: str,
        session_id: str
    ):
        """Stream token usage and latency metrics."""
        message = {
            "type": "metrics",
            "token_count": token_count,
            "latency_ms": latency_ms,
            "agent_id": agent_id,
            "session_id": session_id,
            "timestamp": datetime.now().isoformat()
        }
        await self.broadcast(message)
    
    def get_active_connections_count(self) -> int:
        """Get count of active connections."""
        return len(self.active_connections)
    
    def get_connection_logs(self, client_id: str) -> List[Dict[str, Any]]:
        """Get logs for a specific client."""
        return self.connection_logs.get(client_id, [])


# Global connection manager instance
manager = ConnectionManager()
