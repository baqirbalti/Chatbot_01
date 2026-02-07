import React, { useState } from 'react';
import { adminApi } from '../../services/api';

const UploadDocs = ({ onUploadSuccess }) => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [status, setStatus] = useState('');

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    try {
      await adminApi.uploadFile(file);
      setStatus('Upload successful!');
      setFile(null);
      if (onUploadSuccess) onUploadSuccess();
    } catch (err) {
      setStatus('Upload failed.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div style={{ marginBottom: '20px', padding: '15px', border: '1px solid #ddd', borderRadius: '8px' }}>
      <h3>Upload Document</h3>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} accept=".pdf,.docx,.txt" />
      <button onClick={handleUpload} disabled={!file || uploading} style={{ marginLeft: '10px' }}>
        {uploading ? 'Uploading...' : 'Upload'}
      </button>
      {status && <p style={{ marginTop: '10px', color: status.includes('failed') ? 'red' : 'green' }}>{status}</p>}
    </div>
  );
};

export default UploadDocs;