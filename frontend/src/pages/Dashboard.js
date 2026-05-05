import React, { useState, useEffect } from 'react';
import '../styles/Dashboard.css';
import MetricsPanel from '../components/MetricsPanel';
import EventLog from '../components/EventLog';
import ThoughtTrace from '../components/ThoughtTrace';
import { useWebSocket } from '../hooks/useWebSocket';
import { FiPlay, FiRefreshCw, FiWifiOff, FiWifi } from 'react-icons/fi';

function Dashboard({ isConnected, clientId, ws }) {
  const { events, agentState, metrics, sendMessage } = useWebSocket(ws);
  const [topic, setTopic] = useState('');
  const [researchType, setResearchType] = useState('competitive');
  const [isRunning, setIsRunning] = useState(false);
  const [thoughts, setThoughts] = useState([]);

  // Extract thoughts from events
  useEffect(() => {
    const thoughtEvents = events.filter(e => e.type === 'thought');
    setThoughts(thoughtEvents);
  }, [events]);

  const handleStartResearch = () => {
    if (!topic.trim() || !ws || ws.readyState !== WebSocket.OPEN) {
      alert('Please enter a topic and ensure connection is active');
      return;
    }

    setIsRunning(true);
    sendMessage({
      type: 'research_request',
      topic: topic,
      research_type: researchType
    });
  };

  const handleClear = () => {
    setThoughts([]);
  };

  const latestMetrics = metrics[Object.keys(metrics)[0]] || {};

  return (
    <div className="dashboard">
      {/* Header */}
      <div className="dashboard-header">
        <div className="header-content">
          <h1>AgentBoard</h1>
          <p>Multi-Agent Orchestration with Live Observability</p>
        </div>
        <div className="header-status">
          <div className={`status-indicator ${isConnected ? 'connected' : 'disconnected'}`}>
            {isConnected ? <FiWifi /> : <FiWifiOff />}
          </div>
          <div>
            <div className="status-title">{isConnected ? 'Connected' : 'Disconnected'}</div>
            <div className="status-id">{clientId}</div>
          </div>
        </div>
      </div>

      {/* Control Panel */}
      <div className="control-panel">
        <div className="input-group">
          <label>Research Topic</label>
          <input
            type="text"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="e.g., Competitive analysis of AI startups..."
            disabled={isRunning || !isConnected}
          />
        </div>

        <div className="input-group">
          <label>Research Type</label>
          <select
            value={researchType}
            onChange={(e) => setResearchType(e.target.value)}
            disabled={isRunning || !isConnected}
          >
            <option value="competitive">Competitive Intelligence</option>
            <option value="market">Market Analysis</option>
            <option value="technology">Technology Research</option>
          </select>
        </div>

        <button
          className="btn btn-primary"
          onClick={handleStartResearch}
          disabled={isRunning || !isConnected || !topic.trim()}
        >
          <FiPlay /> {isRunning ? 'Running...' : 'Start Research'}
        </button>

        <button
          className="btn btn-secondary"
          onClick={handleClear}
        >
          <FiRefreshCw /> Clear
        </button>
      </div>

      {/* Main Content Area */}
      <div className="dashboard-content">
        {/* Left Panel - Metrics & Thoughts */}
        <div className="left-panel">
          <MetricsPanel metrics={latestMetrics} />
          <ThoughtTrace thoughts={thoughts} />
        </div>

        {/* Right Panel - Event Log */}
        <div className="right-panel">
          <EventLog events={events} />
        </div>
      </div>

      {/* Footer */}
      <div className="dashboard-footer">
        <div>Events: {events.length} | Active Agents: {Object.keys(agentState).length}</div>
        <div>Backend: ws://localhost:8000 | Frontend: React 18</div>
      </div>
    </div>
  );
}

export default Dashboard;
