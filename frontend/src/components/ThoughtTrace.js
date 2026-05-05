import React from 'react';
import '../styles/ThoughtTrace.css';

function ThoughtTrace({ thoughts }) {
  const displayThoughts = thoughts || [];

  return (
    <div className="thought-trace">
      <div className="thought-header">
        <h3>Agent Thoughts</h3>
      </div>
      
      <div className="thoughts-list">
        {displayThoughts.length === 0 ? (
          <div className="no-thoughts">No thoughts yet...</div>
        ) : (
          displayThoughts.map((thought, index) => (
            <div key={index} className="thought-item">
              <div className="thought-step">Step {thought.step || index + 1}</div>
              <div className="thought-content">
                {thought.thought}
              </div>
              <div className="thought-time">
                {new Date(thought.timestamp).toLocaleTimeString()}
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default ThoughtTrace;
