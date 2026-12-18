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
  get_api_accounts_acctnum: async (data?: any) => {
    const response = await apiClient.get('/api/accounts/{acctNum}', data);
    return response.data;
  },
  get_api_accounts_customer_cifid: async (data?: any) => {
    const response = await apiClient.get('/api/accounts/customer/{cifId}', data);
    return response.data;
  },
  get_api_accounts_acctnum_transactions: async (data?: any) => {
    const response = await apiClient.get('/api/accounts/{acctNum}/transactions', data);
    return response.data;
  },
  post_api_accounts_acctnum_deposit: async (data?: any) => {
    const response = await apiClient.post('/api/accounts/{acctNum}/deposit', data);
    return response.data;
  },
  post_api_accounts_acctnum_withdraw: async (data?: any) => {
    const response = await apiClient.post('/api/accounts/{acctNum}/withdraw', data);
    return response.data;
  },
  post_api_accounts_transfer: async (data?: any) => {
    const response = await apiClient.post('/api/accounts/transfer', data);
    return response.data;
  },
  post_api_accounts_batch_monthly_fees: async (data?: any) => {
    const response = await apiClient.post('/api/accounts/batch/monthly-fees', data);
    return response.data;
  },
  get_api_customers_cifid: async (data?: any) => {
    const response = await apiClient.get('/api/customers/{cifId}', data);
    return response.data;
  },
};

export default apiServices;