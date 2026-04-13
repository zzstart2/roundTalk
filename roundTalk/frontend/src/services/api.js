import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth service
export const authService = {
  login: async (username, password) => {
    const response = await api.post('/api/v1/auth/login', {
      username,
      password,
    });
    return response.data;
  },

  logout: () => {
    localStorage.removeItem('token');
  },
};

// Chat service
export const chatService = {
  getRooms: async () => {
    const response = await api.get('/api/v1/chat/rooms');
    return response.data;
  },

  createRoom: async (name) => {
    const response = await api.post('/api/v1/chat/rooms', { name });
    return response.data;
  },

  getMessages: async (roomId) => {
    const response = await api.get(`/api/v1/chat/rooms/${roomId}/messages`);
    return response.data;
  },

  sendMessage: async (roomId, message) => {
    const response = await api.post(
      `/api/v1/chat/rooms/${roomId}/messages`,
      message
    );
    return response.data;
  },
};

// User service
export const userService = {
  getUsers: async () => {
    const response = await api.get('/api/v1/users');
    return response.data;
  },

  createUser: async (userData) => {
    const response = await api.post('/api/v1/users', userData);
    return response.data;
  },
};

export default api;