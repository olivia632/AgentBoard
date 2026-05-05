import React from 'react';
import '../styles/EventLog.css';
import { FiChevronDown, FiChevronUp } from 'react-icons/fi';

function EventLog({ events }) {
  const [expanded, setExpanded] = React.useState({});

  const toggleExpand = (index) => {
    setExpanded(prev => ({
      ...prev,
      [index]: !prev[index]
    }));
  };

  return (
    <div className="event-log">
      <div className="event-log-header">
        <h3>Event Trace</h3>
        <span className="event-count">{events.length}</span>
      </div>
      
      <div className="events-list">
        {events.length === 0 ? (
          <div className="no-events">No events yet. Start a research task.</div>
        ) : (
          events.map((event, index) => (
            <div key={index} className="event-item">
              <div
                className="event-header"
                onClick={() => toggleExpand(index)}
              >
                <span className={`event-type event-type-${event.type}`}>
                  {event.type}
                </span>
                <span className="event-time">
                  {new Date(event.timestamp).toLocaleTimeString()}
                </span>
                <span className="event-toggle">
                  {expanded[index] ? <FiChevronUp /> : <FiChevronDown />}
                </span>
              </div>

              {expanded[index] && (
                <div className="event-content">
                  <pre>{JSON.stringify(event.data || event, null, 2)}</pre>
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default EventLog;
