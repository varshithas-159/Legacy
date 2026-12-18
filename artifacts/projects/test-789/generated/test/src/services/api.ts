import axios from 'axios';

const API_BASE_URL = (typeof import.meta !== 'undefined' && import.meta.env?.VITE_API_URL) || 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000,
});

export const apiServices = {
  get_modernizedapprecord: async (data?: any) => {
    const response = await apiClient.get('/api/modernizedapp_records/{code}', data);
    return response.data;
  },
  list_modernizedapp_records: async (data?: any) => {
    const response = await apiClient.get('/api/modernizedapp_records', data);
    return response.data;
  },
  create_modernizedapprecord: async (data?: any) => {
    const response = await apiClient.post('/api/modernizedapp_records', data);
    return response.data;
  },
};

export default apiServices;