import apiClient, { handleApiResponse } from './apiClient';
import type {
  ApprovalInstance,
  Notification,
} from '../types/workflow';

export const workflowApi = {
  getMyApprovals: async (
    status?: string
  ): Promise<ApprovalInstance[]> => {
    const { data } = await apiClient.get<any>(
      '/workflow/approvals/my_approvals/',
      { params: { status } }
    );
    return handleApiResponse<ApprovalInstance[]>(data) || [];
  },

  processApproval: async (
    instanceId: number,
    decision: 'approved' | 'rejected' | 'return',
    remarks: string
  ): Promise<ApprovalInstance> => {
    const { data } = await apiClient.post<any>(
      `/workflow/approvals/${instanceId}/process_approval/`,
      { decision, remarks }
    );
    return handleApiResponse<ApprovalInstance>(data);
  },

  getNotifications: async (): Promise<Notification[]> => {
    const { data } = await apiClient.get<any>(
      '/workflow/notifications/'
    );
    return handleApiResponse<Notification[]>(data) || [];
  },

  markNotificationsRead: async (): Promise<void> => {
    await apiClient.post('/workflow/notifications/mark_read/');
  },
};
