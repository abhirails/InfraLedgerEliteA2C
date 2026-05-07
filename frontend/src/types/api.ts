export interface ApiSuccessResponse<T> {
  success: true;
  data: T;
  message?: string;
}

export interface ApiErrorResponse {
  success: false;
  error: string;
  detail?: Record<string, unknown>;
}

export type ApiResponse<T> = ApiSuccessResponse<T> | ApiErrorResponse;

export interface PaginatedData<T> {
  count: number;
  results: T[];
  next: string | null;
  previous: string | null;
}

export interface PaginationParams {
  limit?: number;
  offset?: number;
  search?: string;
  ordering?: string;
}

export interface ApiListResponse<T> {
  success: true;
  data: T[];
  count?: number;
  message?: string;
}
