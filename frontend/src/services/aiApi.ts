import apiClient, { handleApiResponse } from './apiClient';
import type {
  AIConversation,
  AIConversationDetail,
  AIMessage,
} from '../types/ai';

export const aiApi = {
  createConversation: async (
    type: string = 'general',
    title: string = 'New Conversation'
  ): Promise<AIConversation> => {
    const { data } = await apiClient.post<any>(
      '/ai/conversations/new_conversation/',
      { type, title }
    );
    return handleApiResponse<AIConversation>(data);
  },

  getConversations: async (): Promise<AIConversation[]> => {
    const { data } = await apiClient.get<any>(
      '/ai/conversations/'
    );
    return handleApiResponse<AIConversation[]>(data) || [];
  },

  sendMessage: async (
    conversationId: number,
    message: string
  ): Promise<AIMessage> => {
    const { data } = await apiClient.post<any>(
      `/ai/conversations/${conversationId}/send_message/`,
      { message }
    );
    return handleApiResponse<AIMessage>(data);
  },

  getConversation: async (id: number): Promise<AIConversationDetail> => {
    const { data } = await apiClient.get<any>(
      `/ai/conversations/${id}/`
    );
    return handleApiResponse<AIConversationDetail>(data);
  },

  findSSRItems: async (
    query: string,
    filters?: Record<string, unknown>
  ): Promise<any[]> => {
    const { data } = await apiClient.post<any>(
      '/ai/ssr-queries/find_items/',
      { query, filters }
    );
    const results = handleApiResponse<any[]>(data);
    return Array.isArray(results) ? results : [];
  },
};
