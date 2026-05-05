import React, { useState, useEffect, useRef } from 'react';
import './App.css';
import Dashboard from './pages/Dashboard';

function App() {
  const [isConnected, setIsConnected] = useState(false);
  const [clientId, setClientId] = useState('');
  const wsRef = useRef(null);

  useEffect(() => {
    // Generate a unique client ID
    const id = `client_${Math.random().toString(36).substr(2, 9)}`;
    setClientId(id);

    // Connect to WebSocket
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${protocol}//${window.location.hostname}:8000/ws/${id}`;
    
    wsRef.current = new WebSocket(wsUrl);

    wsRef.current.onopen = () => {
      console.log('Connected to AgentBoard backend');
      setIsConnected(true);
    };

    wsRef.current.onerror = (error) => {
      console.error('WebSocket error:', error);
      setIsConnected(false);
    };

    wsRef.current.onclose = () => {
      console.log('Disconnected from backend');
      setIsConnected(false);
    };

    return () => {
      if (wsRef.current) {
        wsRef.current.close();
      }
    };
  }, []);

  return (
    <div className="app">
      <Dashboard 
        isConnected={isConnected} 
        clientId={clientId}
        ws={wsRef.current}
      />
    </div>
  );
}

export default App;
