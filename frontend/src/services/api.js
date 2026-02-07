import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

export const chatApi = {
  sendMessage: async (message) => {
    const response = await axios.post(`${API_BASE_URL}/chat/`, { message });
    return response.data;
  }
};

export const adminApi = {
  uploadFile: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await axios.post(`${API_BASE_URL}/admin/upload`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },
  getDocuments: async () => {
    const response = await axios.get(`${API_BASE_URL}/admin/documents`);
    return response.data;
  },
  deleteDocument: async (filename) => {
    const response = await axios.delete(`${API_BASE_URL}/admin/documents/${filename}`);
    return response.data;
  }
};