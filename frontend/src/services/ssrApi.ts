import apiClient, { handleApiResponse } from './apiClient';
import type {
  SSRSourceFile,
  SSRVersion,
  SSRItem,
  SSRSheet,
  SSRIngestionTask,
  SSRItemStaging,
  PromotionResult,
  ExplorerRowData,
  SSRFileDataset,
  SSRTableGroup,
  SSRNormalizedTableRow,
} from '../types/ssr';
import type { PaginationParams } from '../types/api';

export const ssrApi = {
  // Source files
  uploadSourceFile: async (
    formData: FormData,
    onUploadProgress?: (progressEvent: any) => void
  ): Promise<SSRSourceFile> => {
    const { data } = await apiClient.post<any>(
      '/ssr/source-files/',
      formData,
      {
        headers: {},
        timeout: 120000,
        onUploadProgress,
      }
    );
    return handleApiResponse<SSRSourceFile>(data);
  },

  getSourceFiles: async (
    params?: PaginationParams
  ): Promise<SSRSourceFile[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/source-files/',
      { params }
    );
    return handleApiResponse<SSRSourceFile[]>(data) || [];
  },

  processSourceFile: async (
    sourceFileId: number
  ): Promise<{ task_id: number }> => {
    const { data } = await apiClient.post<any>(
      `/ssr/source-files/${sourceFileId}/process/`
    );
    return handleApiResponse<{ task_id: number }>(data);
  },
  purgeData: async (confirmPhrase: string, scope: string = "subdomain"): Promise<{ deleted_count: number }> => {
    const { data } = await apiClient.post<any>(
      '/ssr/source-files/purge/',
      { confirm_phrase: confirmPhrase, scope }
    );
    return handleApiResponse<{ deleted_count: number }>(data);
  },

  getSheets: async (
    sourceFileId: number
  ): Promise<{ source_file: SSRSourceFile; sheets: SSRSheet[] }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/source-files/${sourceFileId}/sheets/`
    );
    return handleApiResponse<{ source_file: SSRSourceFile; sheets: SSRSheet[] }>(data);
  },

  getSheetData: async (
    sheetId: number,
    params?: { limit?: number; offset?: number }
  ): Promise<{ rows: ExplorerRowData[]; count: number }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/sheets/${sheetId}/data/`,
      { params }
    );
    const results = handleApiResponse<ExplorerRowData[]>(data);
    return { 
      rows: Array.isArray(results) ? results : [], 
      count: data.count ?? (Array.isArray(results) ? results.length : 0) 
    };
  },

  // Versions
  getVersions: async (
    params?: PaginationParams & { status?: string; schedule_type?: string }
  ): Promise<SSRVersion[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/versions/',
      { params }
    );
    return handleApiResponse<SSRVersion[]>(data) || [];
  },

  getVersion: async (id: number): Promise<SSRVersion> => {
    const { data } = await apiClient.get<any>(
      `/ssr/versions/${id}/`
    );
    return handleApiResponse<SSRVersion>(data);
  },

  activateVersion: async (id: number): Promise<void> => {
    await apiClient.post(`/ssr/versions/${id}/activate/`);
  },

  createRevision: async (
    id: number,
    revisionData: { name?: string; version_number?: string; version_code?: string }
  ): Promise<SSRVersion> => {
    const { data } = await apiClient.post<any>(
      `/ssr/versions/${id}/create-revision/`,
      revisionData
    );
    return handleApiResponse<SSRVersion>(data);
  },

  // Items
  getItems: async (
    params?: PaginationParams & {
      version?: number;
      category?: string;
      chapter?: string;
    }
  ): Promise<SSRItem[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/items/',
      { params }
    );
    return handleApiResponse<SSRItem[]>(data) || [];
  },

  searchItems: async (query: string): Promise<SSRItem[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/explorer/search/',
      { params: { q: query } }
    );
    const results = handleApiResponse<any>(data);
    return Array.isArray(results) ? results : results.items || [];
  },

  // Staging / Review
  getStagingItems: async (
    params?: PaginationParams & {
      task_id?: number;
      review_status?: string;
      min_confidence?: number;
    }
  ): Promise<SSRItemStaging[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/staging-items/',
      { params }
    );
    return handleApiResponse<SSRItemStaging[]>(data) || [];
  },

  getReviewQueue: async (
    params?: PaginationParams & { task_id?: number; min_confidence?: number }
  ): Promise<SSRItemStaging[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/staging-items/review_queue/',
      { params }
    );
    return handleApiResponse<SSRItemStaging[]>(data) || [];
  },

  bulkReview: async (
    stagingIds: number[],
    action: 'review' | 'reject'
  ): Promise<{ updated_count: number; new_status: string }> => {
    const { data } = await apiClient.post<any>(
      '/ssr/staging-items/bulk_review/',
      { staging_ids: stagingIds, action }
    );
    return handleApiResponse<{ updated_count: number; new_status: string }>(data);
  },

  bulkPromote: async (
    stagingIds: number[],
    versionId: number
  ): Promise<PromotionResult> => {
    const { data } = await apiClient.post<any>(
      '/ssr/staging-items/bulk_promote/',
      { staging_ids: stagingIds, version_id: versionId }
    );
    return handleApiResponse<PromotionResult>(data);
  },

  aiReconstruct: async (taskId: number): Promise<void> => {
    await apiClient.post('/ssr/staging-items/ai_reconstruct/', {
      task_id: taskId,
    });
  },

  // Ingestion tasks
  getIngestionTasks: async (
    params?: PaginationParams
  ): Promise<SSRIngestionTask[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/ingestion-tasks/',
      { params }
    );
    return handleApiResponse<SSRIngestionTask[]>(data) || [];
  },

  getIngestionTask: async (id: number): Promise<SSRIngestionTask> => {
    const { data } = await apiClient.get<any>(
      `/ssr/ingestion-tasks/${id}/`
    );
    return handleApiResponse<SSRIngestionTask>(data);
  },

  getPdfPages: async (sourceFileId: number): Promise<any[]> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/source-files/${sourceFileId}/pdf-pages/`
    );
    return handleApiResponse<any[]>(data) || [];
  },

  getPageData: async (pageId: number): Promise<{ 
    page: any; 
    tables: any[]; 
    layout_tables: any[];
    extracted_tables: any[];
  }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/pages/${pageId}/data/`
    );
    return handleApiResponse<{ 
      page: any; 
      tables: any[]; 
      layout_tables: any[];
      extracted_tables: any[];
    }>(data);
  },

  explorer: {
    extractedTables: async (
      sourceFileId: number,
      params?: { page?: number; type?: string }
    ) => {
      const { data } = await apiClient.get<any>(
        `/ssr/explorer/source-files/${sourceFileId}/extracted-tables/`,
        { params }
      );
      return data; // Return raw response because it has 'success', 'data', 'source_file'
    },

    extractedTableDetail: async (tableId: number) => {
      const { data } = await apiClient.get<any>(
        `/ssr/explorer/extracted-tables/${tableId}/`
      );
      return data;
    },
  },

  dataset: {
    list: async (params?: PaginationParams) => {
      const { data } = await apiClient.get<any>('/ssr/file-datasets/', { params });
      return handleApiResponse<SSRFileDataset[]>(data) || [];
    },
    get: async (id: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/${id}/`);
      return handleApiResponse<SSRFileDataset>(data);
    },
    getBySourceFile: async (sourceFileId: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/source-files/${sourceFileId}/summary/`);
      return handleApiResponse<SSRFileDataset | null>(data);
    },
    build: async (sourceFileId: number) => {
      const { data } = await apiClient.post<any>(
        `/ssr/file-datasets/source-files/${sourceFileId}/build/`, 
        {},
        { timeout: 180000 } // Long timeout for build initialization
      );
      return handleApiResponse<any>(data);
    },
    stop: async (datasetId: number) => {
      const { data } = await apiClient.post<any>(`/ssr/file-datasets/${datasetId}/stop/`);
      return handleApiResponse<any>(data);
    },
    getGroups: async (id: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/${id}/groups/`);
      return handleApiResponse<SSRTableGroup[]>(data) || [];
    },
    getGroupRows: async (groupId: number, params?: PaginationParams & { search?: string; page_number?: number; item_no?: string }) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/groups/${groupId}/rows/`, { params });
      return {
        rows: handleApiResponse<SSRNormalizedTableRow[]>(data) || [],
        count: data.count || 0
      };
    }
  },
};
