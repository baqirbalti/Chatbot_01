import React from 'react';
import ChatWidget from './ChatWidget/ChatWidget';

const Layout = ({ children }) => {
  return (
    <div className="app-layout">
      <header style={{ padding: '20px', background: '#333', color: '#fff' }}>
        <h1>Company Portal</h1>
      </header>
      <main style={{ padding: '20px' }}>
        {children}
      </main>
      {/* Chat Widget mounted globally */}
      <ChatWidget />
    </div>
  );
};

export default Layout;