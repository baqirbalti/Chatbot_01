import React, { useState } from 'react';
import Layout from '../components/Layout';
import UploadDocs from '../components/Admin/UploadDocs';
import DocumentList from '../components/Admin/DocumentList';

const AdminPage = () => {
  const [refresh, setRefresh] = useState(0);

  return (
    <Layout>
      <h2>Admin Knowledge Base Management</h2>
      <UploadDocs onUploadSuccess={() => setRefresh(prev => prev + 1)} />
      <DocumentList refreshTrigger={refresh} />
    </Layout>
  );
};

export default AdminPage;