# 📡 WebSocket Protocol Reference

Complete documentation of all WebSocket events in AgentBoard.

## Connection

### Establish Connection

```
ws://localhost:8000/ws/{client_id}
```

On successful connection, server sends:

```json
{
  "type": "connection",
  "status": "connected",
  "client_id": "client_xyz123",
  "timestamp": "2024-05-05T10:30:45.123456",
  "total_connections": 1
}
```

## Client → Server: Request Messages

### Start Research Request

```json
{
  "type": "research_request",
  "topic": "AI startup competitive landscape",
  "research_type": "competitive"
}
```

**Parameters:**
- `topic` (required): The research subject
- `research_type` (optional): One of: `competitive`, `market`, `technology`

**Response:** Series of server events (see below)

### Ping

```json
{
  "type": "ping"
}
```

**Response:**

```json
{
  "type": "pong",
  "timestamp": "2024-05-05T10:30:46.123456"
}
```

## Server → Client: Event Messages

All server messages follow this structure:

```json
{
  "type": "event_type",
  "event_type": "specific_event_or_null",
  "agent_id": "research_agent_1",
  "session_id": "session_uuid",
  "data": { ...event_specific_data },
  "timestamp": "2024-05-05T10:30:45.123456"
}
```

### Event Types

#### 1. Connection Event

Sent when client connects or connection status changes.

```json
{
  "type": "connection",
  "status": "connected",
  "client_id": "client_xyz",
  "timestamp": "2024-05-05T10:30:45.123456",
  "total_connections": 5
}
```

#### 2. Agent Event

Sent when agent lifecycle events occur.

```json
{
  "type": "agent_event",
  "event_type": "research_started",
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "data": {
    "topic": "AI trends",
    "research_type": "competitive"
  },
  "timestamp": "2024-05-05T10:30:45.123456"
}
```

**Possible `event_type` values:**
- `research_started` - Agent beginning research
- `research_completed` - Research finished
- `step_completed` - Individual step completed
- `error` - Error during execution

#### 3. Thought Event

Agent's reasoning/thinking steps.

```json
{
  "type": "thought",
  "thought": "Planning research approach for competitive analysis",
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "step": 1,
  "timestamp": "2024-05-05T10:30:45.234567"
}
```

**Fields:**
- `thought`: String describing the agent's thought
- `step`: Sequential step number (1, 2, 3, ...)

#### 4. Tool Call Event

Sent when agent invokes a tool.

```json
{
  "type": "tool_call",
  "tool_name": "search_web",
  "inputs": {
    "query": "AI startups 2024",
    "num_results": 5
  },
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "timestamp": "2024-05-05T10:30:45.345678"
}
```

**Fields:**
- `tool_name`: Tool being called
- `inputs`: Parameters passed to tool

#### 5. Tool Result Event

Result from tool execution.

```json
{
  "type": "tool_result",
  "tool_name": "search_web",
  "result": {
    "query": "AI startups 2024",
    "results_found": 5,
    "status": "success",
    "sources": ["source1", "source2"]
  },
  "duration_ms": 250.5,
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "timestamp": "2024-05-05T10:30:45.567890"
}
```

**Fields:**
- `result`: Tool's returned data
- `duration_ms`: Execution time in milliseconds

#### 6. Metrics Event

Performance metrics from agent execution.

```json
{
  "type": "metrics",
  "token_count": 1250,
  "latency_ms": 1500.75,
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "timestamp": "2024-05-05T10:30:47.890123"
}
```

**Fields:**
- `token_count`: Tokens consumed in this step
- `latency_ms`: Time taken (milliseconds)

#### 7. Pong Event

Response to ping keep-alive.

```json
{
  "type": "pong",
  "timestamp": "2024-05-05T10:30:46.123456"
}
```

## Event Sequences

### Typical Research Flow

```
1. Client connects
   → Server: connection event

2. Client sends research_request
   → Server: agent_event (research_started)
   → Server: thought (step 1: planning)
   → Server: tool_call (search_web)
   → Server: tool_result (search results)
   
3. Agent analyzes
   → Server: thought (step 2: analyzing)
   → Server: tool_call (competitive_analysis)
   → Server: tool_result (analysis results)
   
4. Agent summarizes
   → Server: thought (step 3: summarizing)
   → Server: metrics (token count, latency)
   → Server: agent_event (research_completed)
```

### Multiple Tools Example

```
research_request
  ↓
agent_event: research_started
  ↓
thought: "Starting research..."
  ↓
tool_call: search_web
  ↓
tool_result: search results
  ↓
thought: "Running competitive analysis..."
  ↓
tool_call: analyze_competitive_landscape
  ↓
tool_result: competitive data
  ↓
thought: "Summarizing findings..."
  ↓
tool_call: summarize_content
  ↓
tool_result: summary
  ↓
metrics: {token_count: 2500, latency_ms: 3200}
  ↓
agent_event: research_completed
```

## Error Handling

### Connection Errors

- **Connection closed**: Server disconnects (network issue, timeout)
  - Frontend should attempt reconnection with backoff
  
- **Invalid message format**: Server may close connection
  - Ensure JSON is valid
  - Check required fields

### Tool Execution Errors

Tool errors are sent in result event with error data:

```json
{
  "type": "tool_result",
  "tool_name": "search_web",
  "result": {
    "error": "Search timed out",
    "error_type": "timeout"
  },
  "duration_ms": 10000,
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "timestamp": "2024-05-05T10:30:55.789012"
}
```

### Agent Errors

Agent-level errors:

```json
{
  "type": "agent_event",
  "event_type": "error",
  "agent_id": "research_agent_1",
  "session_id": "sess_abc123",
  "data": {
    "error": "OpenAI API error: Rate limit exceeded",
    "error_type": "api_error",
    "recoverable": true
  },
  "timestamp": "2024-05-05T10:30:45.123456"
}
```

## Implementation Examples

### JavaScript/Frontend

```javascript
// Connect
const ws = new WebSocket(`ws://localhost:8000/ws/${clientId}`);

// Send research request
ws.send(JSON.stringify({
  type: 'research_request',
  topic: 'AI trends',
  research_type: 'competitive'
}));

// Handle messages
ws.onmessage = (event) => {
  const message = JSON.parse(event.data);
  
  switch(message.type) {
    case 'agent_event':
      console.log('Agent event:', message.event_type);
      break;
    case 'thought':
      console.log('Agent thought:', message.thought);
      addToThoughtList(message);
      break;
    case 'tool_call':
      console.log('Tool called:', message.tool_name);
      break;
    case 'tool_result':
      console.log('Tool result:', message.result);
      addToEventLog(message);
      break;
    case 'metrics':
      updateMetricsDisplay(message);
      break;
  }
};

// Keep alive
setInterval(() => {
  ws.send(JSON.stringify({ type: 'ping' }));
}, 30000);
```

### Python/Backend

```python
import asyncio
import json
from fastapi import WebSocket

async def handle_research_request(websocket: WebSocket, request: dict):
    topic = request.get('topic')
    
    # Stream thought
    await manager.stream_thought(
        thought=f"Planning research for: {topic}",
        agent_id="research_agent_1",
        session_id="sess_123",
        step=1
    )
    
    # Multiple tools
    tools_to_run = ['search_web', 'competitive_analysis']
    
    for tool in tools_to_run:
        # Stream tool call
        await manager.stream_tool_call(
            tool_name=tool,
            inputs={'query': topic},
            agent_id="research_agent_1",
            session_id="sess_123"
        )
        
        # Execute and stream result
        result = await execute_tool(tool, topic)
        await manager.stream_tool_result(
            tool_name=tool,
            result=result,
            duration_ms=500.0,
            agent_id="research_agent_1",
            session_id="sess_123"
        )
```

## Best Practices

1. **Always validate JSON** before sending
2. **Include session_id** consistently for tracing
3. **Handle disconnection** gracefully with reconnect logic
4. **Log all events** for debugging
5. **Implement keep-alive** ping/pong at 30s intervals
6. **Store metrics** for performance analysis
7. **Handle errors** without crashing UI
8. **Use timestamps** for proper event ordering

## Rate Limits

- No hard limits currently (add in production)
- Recommended: 100 events/second max per client
- Tool timeout: 10 seconds default (configurable)

## Backwards Compatibility

Protocol is versioned via event structure. If breaking changes occur:
- New fields are added, old ones retained
- Clients should ignore unknown fields
- Type field always appears first

---

For implementation, see:
- Frontend: `frontend/src/hooks/useWebSocket.js`
- Backend: `backend/app/websocket/manager.py`
- API: `backend/app/api/routes.py`
