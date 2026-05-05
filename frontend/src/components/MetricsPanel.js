import React from 'react';
import '../styles/MetricsPanel.css';
import { FiZap, FiClock } from 'react-icons/fi';

function MetricsPanel({ metrics }) {
  const displayMetrics = metrics || {};
  const latency = displayMetrics.latency_ms || 0;
  const tokens = displayMetrics.token_count || 0;

  return (
    <div className="metrics-panel">
      <div className="metric-card">
        <div className="metric-header">
          <FiZap className="metric-icon" />
          <span>Token Usage</span>
        </div>
        <div className="metric-value">{tokens.toLocaleString()}</div>
        <div className="metric-label">tokens</div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <FiClock className="metric-icon" />
          <span>Latency</span>
        </div>
        <div className="metric-value">{latency.toFixed(2)}</div>
        <div className="metric-label">ms</div>
      </div>
    </div>
  );
}

export default MetricsPanel;
