import React from 'react';
import ChatHeader from './ChatHeader';
import ChatMessages from './ChatMessages';
import ChatInput from './ChatInput';
import { useChat } from '../../hooks/useChat';

const ChatWindow = ({ isOpen, onClose }) => {
  const { messages, loading, sendMessage } = useChat();

  if (!isOpen) return null;

  return (
    <div className="chat-window">
      <ChatHeader onClose={onClose} />
      <ChatMessages messages={messages} />
      <ChatInput onSend={sendMessage} loading={loading} />
    </div>
  );
};

export default ChatWindow;