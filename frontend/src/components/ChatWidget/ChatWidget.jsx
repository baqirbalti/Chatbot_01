import React, { useState } from 'react';
import ChatWindow from './ChatWindow';
import '../../styles/chat.css';

const ChatWidget = () => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="chat-widget-container">
      <ChatWindow isOpen={isOpen} onClose={() => setIsOpen(false)} />
      {!isOpen && (
        <button className="chat-toggle-btn" onClick={() => setIsOpen(true)}>
          💬
        </button>
      )}
    </div>
  );
};

export default ChatWidget;