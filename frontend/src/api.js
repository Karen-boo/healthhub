import axios from 'axios';

// Create an instance with your backend URL
const api = axios.create({
  baseURL: 'http://localhost:8000',
});

// Interceptor to add the "Bearer" token to every request automatically
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;