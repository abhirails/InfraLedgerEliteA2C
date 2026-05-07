import apiClient from "./client";

export interface MarkdownPage {
  id: number;
  page_number: number;
  markdown: string;
  has_ai_tables?: boolean;
  tables_count?: number;
  rows_count?: number;
}

export interface AITableColumn {
  name: string;
  label?: string;
  type?: string;
  source?: "explicit" | "inferred" | string;
}

export interface AINormalizedRow {
  id: number;
  page_number: number;
  row_index: number;
  category: string;
  normalized_data: Record<string, any>;
  raw_cells: string[];
  confidence: number;
  is_approved?: boolean;
  is_rejected?: boolean;
}

export interface AITableCandidate {
  id: number;
  title: string;
  category: string;
  table_type?: string;
  confidence: number;
  detected_columns: AITableColumn[];
  raw_markdown_block?: string;
  rows_count?: number;
  page_number?: number;
  rows?: AINormalizedRow[];
}

export interface AIMarkdownDatasetResponse {
  source_file_id: number;
  source_file_name: string;
  status: string;
  pages: MarkdownPage[];
  tables: AITableCandidate[];
  summary: {
    pages_count: number;
    tables_count: number;
    rows_count: number;
    approved_rows_count?: number;
    rejected_rows_count?: number;
  };
}

export async function getAIMarkdownDataset(sourceFileId: number) {
  const response = await apiClient.get<AIMarkdownDatasetResponse>(
    `/ssr/source-files/${sourceFileId}/ai-markdown-dataset/`
  );

  return response.data;
}

export async function runAIMarkdownCategorization(sourceFileId: number) {
  const response = await apiClient.post(
    `/ssr/source-files/${sourceFileId}/ai-categorize-markdown/`
  );

  return response.data;
}

export async function approveNormalizedRow(rowId: number) {
  const response = await apiClient.post(
    `/ssr/ai-normalized-rows/${rowId}/approve/`
  );

  return response.data;
}

export async function rejectNormalizedRow(rowId: number) {
  const response = await apiClient.post(
    `/ssr/ai-normalized-rows/${rowId}/reject/`
  );

  return response.data;
}

export async function approveTableCandidate(tableId: number) {
  const response = await apiClient.post(
    `/ssr/ai-table-candidates/${tableId}/approve/`
  );

  return response.data;
}

export async function promoteTableCandidate(tableId: number) {
  const response = await apiClient.post(
    `/ssr/ai-table-candidates/${tableId}/promote/`
  );

  return response.data;
}
