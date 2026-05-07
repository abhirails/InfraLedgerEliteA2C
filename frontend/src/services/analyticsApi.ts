import apiClient, { handleApiResponse } from './apiClient';
import type { DashboardStats, BudgetVsActual, RateTrend } from '../types/analytics';

export const analyticsApi = {
  getDashboardStats: async (): Promise<DashboardStats> => {
    const { data } = await apiClient.get<any>(
      '/analytics/dashboard/'
    );
    return handleApiResponse<DashboardStats>(data);
  },

  getBudgetVsActual: async (): Promise<BudgetVsActual[]> => {
    const { data } = await apiClient.get<any>(
      '/analytics/budget-vs-actual/'
    );
    return handleApiResponse<BudgetVsActual[]>(data) || [];
  },

  getRateTrends: async (category?: string): Promise<RateTrend[]> => {
    const { data } = await apiClient.get<any>(
      '/analytics/rate-trends/',
      { params: { category } }
    );
    return handleApiResponse<RateTrend[]>(data) || [];
  },
};
