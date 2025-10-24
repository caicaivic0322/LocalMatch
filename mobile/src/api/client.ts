import axios from 'axios';

import { useAuthStore } from '../state/store';

export const api = axios.create({
  baseURL: process.env.API_BASE_URL ?? 'http://localhost:8000/api/v1'
});

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) {
    config.headers = config.headers ?? {};
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const requestCode = (destination: string, channel: 'sms' | 'email') =>
  api.post('/auth/request-code', { destination, channel });

export const verifyCode = (destination: string, channel: 'sms' | 'email', code: string) =>
  api.post('/auth/verify-code', { destination, channel, code });

export const fetchProfile = () => api.get('/profile/me');
export const updateProfile = (payload: Record<string, unknown>) => api.put('/profile', payload);
export const fetchDiscovery = () => api.get('/discovery/feed');
export const likeUser = (target_user_id: string) => api.post('/match/like', { target_user_id, action: 'like' });
export const sendMessage = (matchId: number, payload: Record<string, unknown>) =>
  api.post(`/messages/${matchId}`, payload);
