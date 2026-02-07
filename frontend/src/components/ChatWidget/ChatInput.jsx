import React, { useState } from 'react';

const ChatInput = ({ onSend, loading }) => {
  const [text, setText] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (text.trim() && !loading) {
      onSend(text);
      setText('');
    }
  };

  return (
    <form className="chat-input-area" onSubmit={handleSubmit}>
      <input 
        type="text" 
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Ask a question..."
        disabled={loading}
        style={{ flex: 1, padding: '8px', borderRadius: '4px', border: '1px solid #ddd' }}
      />
      <button type="submit" disabled={loading} style={{ padding: '8px 12px' }}>
        {loading ? '...' : 'Send'}
      </button>
    </form>
  );
};

export default ChatInput;