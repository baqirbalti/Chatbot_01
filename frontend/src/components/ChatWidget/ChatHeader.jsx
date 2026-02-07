import React from 'react';

const ChatHeader = ({ onClose }) => {
  return (
    <div style={{ padding: '10px', background: '#007bff', color: 'white', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
      <span style={{ fontWeight: 'bold' }}>Company Assistant</span>
      <button onClick={onClose} style={{ background: 'transparent', border: 'none', color: 'white', cursor: 'pointer', fontSize: '18px' }}>&times;</button>
    </div>
  );
};

export default ChatHeader;