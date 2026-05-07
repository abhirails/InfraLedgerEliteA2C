import apiClient, { handleApiResponse } from './apiClient';
import type {
  MeasurementBook,
  RABill,
} from '../types/billing';
import type { PaginationParams } from '../types/api';

export const billingApi = {
  getMeasurementBooks: async (
    params?: PaginationParams & { work_order_id?: number }
  ): Promise<MeasurementBook[]> => {
    const { data } = await apiClient.get<any>(
      '/billing/measurement-books/',
      { params }
    );
    return handleApiResponse<MeasurementBook[]>(data) || [];
  },

  createMeasurementBook: async (
    workOrderId: number,
    mbData: {
      period_from: string;
      period_to: string;
      items: Array<{
        work_order_item_id: number;
        current_quantity: number;
        location: string;
      }>;
    }
  ): Promise<MeasurementBook> => {
    const { data } = await apiClient.post<any>(
      '/billing/measurement-books/create_from_workorder/',
      { work_order_id: workOrderId, ...mbData }
    );
    return handleApiResponse<MeasurementBook>(data);
  },

  getRABills: async (params?: PaginationParams): Promise<RABill[]> => {
    const { data } = await apiClient.get<any>(
      '/billing/ra-bills/',
      { params }
    );
    return handleApiResponse<RABill[]>(data) || [];
  },

  createRABill: async (mbId: number): Promise<RABill> => {
    const { data } = await apiClient.post<any>(
      '/billing/ra-bills/create_from_mb/',
      { mb_id: mbId }
    );
    return handleApiResponse<RABill>(data);
  },
};
