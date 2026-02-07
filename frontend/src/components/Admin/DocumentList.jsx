import React, { useEffect, useState } from 'react';
import { adminApi } from '../../services/api';

const DocumentList = ({ refreshTrigger }) => {
  const [docs, setDocs] = useState([]);

  useEffect(() => {
    loadDocs();
  }, [refreshTrigger]);

  const loadDocs = async () => {
    try {
      const data = await adminApi.getDocuments();
      setDocs(data);
    } catch (error) {
      console.error("Failed to load docs", error);
    }
  };

  const handleDelete = async (filename) => {
    if (window.confirm(`Delete ${filename}?`)) {
      await adminApi.deleteDocument(filename);
      loadDocs();
    }
  };

  return (
    <div>
      <h3>Available Documents</h3>
      <ul>
        {docs.map((doc) => (
          <li key={doc.filename} style={{ marginBottom: '5px' }}>
            {doc.filename} 
            <button onClick={() => handleDelete(doc.filename)} style={{ marginLeft: '10px', color: 'red' }}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default DocumentList;