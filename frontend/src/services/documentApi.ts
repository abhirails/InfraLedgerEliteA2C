import apiClient, { handleApiResponse } from './apiClient';

export interface DocumentUploadResponse {
  message: string;
  document: {
    id: number;
    file: string;
    document_type: string;
    status: string;
    created_at: string;
  };
}

export const documentApi = {
  uploadDocument: async (
    file: File,
    documentType: string = 'OTHER'
  ): Promise<DocumentUploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('document_type', documentType);

    const { data } = await apiClient.post<any>(
      '/documents/upload/',
      formData,
      {
        timeout: 120000,
      }
    );
    return handleApiResponse<DocumentUploadResponse>(data);
  },

  getDocument: async (id: number): Promise<any> => {
    const { data } = await apiClient.get<any>(`/documents/${id}/`);
    return handleApiResponse<any>(data);
  },
};
