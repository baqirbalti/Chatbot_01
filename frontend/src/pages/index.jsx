import React from 'react';
import Layout from '../components/Layout';
import { Link } from 'react-router-dom';

const HomePage = () => {
  return (
    <Layout>
      <h2>Welcome to the Employee Dashboard</h2>
      <p>Here is your daily news and tasks...</p>
      <Link to="/admin">Go to Admin Panel</Link>
    </Layout>
  );
};

export default HomePage;