import { useEffect, useState, useCallback } from 'react';

export const useWebSocket = (ws) => {
  const [events, setEvents] = useState([]);
  const [agentState, setAgentState] = useState({});
  const [metrics, setMetrics] = useState({});

  const handleMessage = useCallback((event) => {
    const message = JSON.parse(event.data);
    
    // Add to events log
    setEvents(prev => [...prev, message].slice(-100)); // Keep last 100 events
    
    // Update agent state based on event type
    switch (message.type) {
      case 'agent_event':
        setAgentState(prev => ({
          ...prev,
          [message.agent_id]: {
            ...prev[message.agent_id],
            event_type: message.event_type,
            data: message.data,
            timestamp: message.timestamp
          }
        }));
        break;
      
      case 'metrics':
        setMetrics(prev => ({
          ...prev,
          [message.agent_id]: {
            token_count: message.token_count,
            latency_ms: message.latency_ms,
            timestamp: message.timestamp
          }
        }));
        break;
      
      default:
        break;
    }
  }, []);

  useEffect(() => {
    if (!ws) return;
    
    ws.addEventListener('message', handleMessage);
    return () => ws.removeEventListener('message', handleMessage);
  }, [ws, handleMessage]);

  const sendMessage = useCallback((message) => {
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify(message));
    }
  }, [ws]);

  return {
    events,
    agentState,
    metrics,
    sendMessage
  };
};
