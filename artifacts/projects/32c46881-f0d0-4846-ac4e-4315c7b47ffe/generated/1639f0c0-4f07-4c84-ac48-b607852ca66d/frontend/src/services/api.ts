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
  get_owners_new: async (data?: any) => {
    const response = await apiClient.get('/owners/new', data);
    return response.data;
  },
  post_owners_new: async (data?: any) => {
    const response = await apiClient.post('/owners/new', data);
    return response.data;
  },
  get_owners_find: async (data?: any) => {
    const response = await apiClient.get('/owners/find', data);
    return response.data;
  },
  get_owners: async (data?: any) => {
    const response = await apiClient.get('/owners', data);
    return response.data;
  },
  get_owners_ownerid_edit: async (data?: any) => {
    const response = await apiClient.get('/owners/{ownerId}/edit', data);
    return response.data;
  },
  post_owners_ownerid_edit: async (data?: any) => {
    const response = await apiClient.post('/owners/{ownerId}/edit', data);
    return response.data;
  },
  get_owners_ownerid: async (data?: any) => {
    const response = await apiClient.get('/owners/{ownerId}', data);
    return response.data;
  },
  get_owners_ownerid_pets_new: async (data?: any) => {
    const response = await apiClient.get('/owners/{ownerId}/pets/new', data);
    return response.data;
  },
  post_owners_ownerid_pets_new: async (data?: any) => {
    const response = await apiClient.post('/owners/{ownerId}/pets/new', data);
    return response.data;
  },
  get_owners_ownerid_pets_petid_edit: async (data?: any) => {
    const response = await apiClient.get('/owners/{ownerId}/pets/{petId}/edit', data);
    return response.data;
  },
  post_owners_ownerid_pets_petid_edit: async (data?: any) => {
    const response = await apiClient.post('/owners/{ownerId}/pets/{petId}/edit', data);
    return response.data;
  },
  get_owners_ownerid_pets_petid_visits_new: async (data?: any) => {
    const response = await apiClient.get('/owners/{ownerId}/pets/{petId}/visits/new', data);
    return response.data;
  },
  post_owners_ownerid_pets_petid_visits_new: async (data?: any) => {
    const response = await apiClient.post('/owners/{ownerId}/pets/{petId}/visits/new', data);
    return response.data;
  },
  get_oups: async (data?: any) => {
    const response = await apiClient.get('/oups', data);
    return response.data;
  },
  get_root: async (data?: any) => {
    const response = await apiClient.get('/', data);
    return response.data;
  },
  get_vets_html: async (data?: any) => {
    const response = await apiClient.get('/vets.html', data);
    return response.data;
  },
  get_vets: async (data?: any) => {
    const response = await apiClient.get('/vets', data);
    return response.data;
  },
};

export default apiServices;