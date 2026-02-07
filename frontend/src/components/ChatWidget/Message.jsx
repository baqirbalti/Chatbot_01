import React from 'react';

const Message = ({ msg }) => {
  return (
    <div className={`message ${msg.role}`}>
      <div className="text">{msg.content}</div>
      {msg.sources && msg.sources.length > 0 && (
        <div className="sources">
          Sources: {msg.sources.map(s => s.source).join(', ')}
        </div>
      )}
    </div>
  );
};

export default Message;