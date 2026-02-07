import React, { useEffect, useRef } from 'react';
import Message from './Message';

const ChatMessages = ({ messages }) => {
  const endRef = useRef(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div className="chat-messages">
      {messages.map((msg, index) => (
        <Message key={index} msg={msg} />
      ))}
      <div ref={endRef} />
    </div>
  );
};

export default ChatMessages;