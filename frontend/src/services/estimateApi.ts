import apiClient, { handleApiResponse } from './apiClient';
import type {
  ProjectEstimate,
  BOQItem,
  CreateEstimateRequest,
  AddBOQItemRequest,
} from '../types/estimate';
import type { PaginationParams } from '../types/api';

export const estimateApi = {
  getEstimates: async (
    params?: PaginationParams & { status?: string }
  ): Promise<ProjectEstimate[]> => {
    const { data } = await apiClient.get<any>(
      '/estimator/estimates/',
      { params }
    );
    return handleApiResponse<ProjectEstimate[]>(data) || [];
  },

  getEstimate: async (id: number): Promise<ProjectEstimate> => {
    const { data } = await apiClient.get<any>(
      `/estimator/estimates/${id}/`
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  createEstimate: async (
    estimateData: CreateEstimateRequest
  ): Promise<ProjectEstimate> => {
    const { data } = await apiClient.post<any>(
      '/estimator/estimates/',
      estimateData
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  updateEstimate: async (
    id: number,
    estimateData: Partial<ProjectEstimate>
  ): Promise<ProjectEstimate> => {
    const { data } = await apiClient.patch<any>(
      `/estimator/estimates/${id}/`,
      estimateData
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  lockEstimate: async (
    id: number,
    authority: string,
    reason: string
  ): Promise<ProjectEstimate> => {
    const { data } = await apiClient.post<any>(
      `/estimator/estimates/${id}/lock/`,
      { authority, reason }
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  submitEstimate: async (id: number): Promise<ProjectEstimate> => {
    const { data } = await apiClient.post<any>(
      `/estimator/estimates/${id}/submit/`
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  // BOQ Items
  addBOQItem: async (
    estimateId: number,
    itemData: AddBOQItemRequest
  ): Promise<BOQItem> => {
    const { data } = await apiClient.post<any>(
      `/estimator/estimates/${estimateId}/boq-items/`,
      itemData
    );
    return handleApiResponse<BOQItem>(data);
  },

  updateBOQItem: async (
    estimateId: number,
    itemId: number,
    itemData: Partial<BOQItem>
  ): Promise<BOQItem> => {
    const { data } = await apiClient.patch<any>(
      `/estimator/estimates/${estimateId}/boq-items/${itemId}/`,
      itemData
    );
    return handleApiResponse<BOQItem>(data);
  },

  deleteBOQItem: async (
    estimateId: number,
    itemId: number
  ): Promise<void> => {
    await apiClient.delete(
      `/estimator/estimates/${estimateId}/boq-items/${itemId}/`
    );
  },

  searchSSRItems: async (
    query: string,
    department?: string
  ): Promise<any[]> => {
    const { data } = await apiClient.get<any>('/estimator/ssr-search/', {
      params: { query, department },
    });
    return handleApiResponse<any[]>(data) || [];
  },
};
