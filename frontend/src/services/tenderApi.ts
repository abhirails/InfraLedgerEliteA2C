import apiClient, { handleApiResponse } from './apiClient';
import type {
  Tender,
  Contractor,
  Bid,
  WorkOrder,
} from '../types/tender';
import type { PaginationParams } from '../types/api';

export const tenderApi = {
  getTenders: async (
    params?: PaginationParams & { status?: string }
  ): Promise<Tender[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/tenders/',
      { params }
    );
    return handleApiResponse<Tender[]>(data) || [];
  },

  getTender: async (id: number): Promise<Tender> => {
    const { data } = await apiClient.get<any>(
      `/tender/tenders/${id}/`
    );
    return handleApiResponse<Tender>(data);
  },

  createTenderFromEstimate: async (
    estimateId: number,
    tenderData: { title?: string; work_description?: string }
  ): Promise<Tender> => {
    const { data } = await apiClient.post<any>(
      '/tender/tenders/create-from-estimate/',
      { estimate_id: estimateId, ...tenderData }
    );
    return handleApiResponse<Tender>(data);
  },

  evaluateBids: async (tenderId: number): Promise<any> => {
    const { data } = await apiClient.post<any>(
      `/tender/tenders/${tenderId}/evaluate_bids/`
    );
    return handleApiResponse<any>(data);
  },

  getContractors: async (
    params?: PaginationParams
  ): Promise<Contractor[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/contractors/',
      { params }
    );
    return handleApiResponse<Contractor[]>(data) || [];
  },

  getBids: async (params?: PaginationParams): Promise<Bid[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/bids/',
      { params }
    );
    return handleApiResponse<Bid[]>(data) || [];
  },

  getWorkOrders: async (params?: PaginationParams): Promise<WorkOrder[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/work-orders/',
      { params }
    );
    return handleApiResponse<WorkOrder[]>(data) || [];
  },
};
