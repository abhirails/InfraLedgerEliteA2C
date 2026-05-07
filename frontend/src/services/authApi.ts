import apiClient from './apiClient';
import type { TokenResponse, User } from '../types/auth';

export const authApi = {
  login: async (username: string, password: string): Promise<TokenResponse> => {
    const { data } = await apiClient.post<TokenResponse>('/auth/token/', {
      username,
      password,
    });
    return data;
  },

  refreshToken: async (refresh: string): Promise<TokenResponse> => {
    const { data } = await apiClient.post<TokenResponse>('/auth/refresh/', {
      refresh,
    });
    return data;
  },

  getProfile: async (): Promise<User> => {
    const { data } = await apiClient.get<{ success: true; data: User }>(
      '/core/me/'
    );
    return data.data || data;
  },
};
