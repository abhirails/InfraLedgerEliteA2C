export interface SSRSourceFile {
  id: number;
  tenant: number;
  file_name: string;
  file_type: 'excel' | 'pdf';
  file_size: number;
  file_checksum: string;
  total_pages: number | null;
  has_ocr: boolean;
  ocr_confidence: number | null;
  upload_status: SSRUploadStatus;
  uploaded_by: number | null;
  uploaded_at: string;
  processed_at: string | null;
  metadata: Record<string, unknown>;
}

export type SSRUploadStatus = 'pending' | 'processing' | 'completed' | 'failed';

export interface SSRVersion {
  id: number;
  uuid: string;
  name: string;
  version_number: string;
  version_code: string;
  effective_from: string | null;
  effective_to: string | null;
  department: string;
  region: string;
  schedule_type: SSRScheduleType;
  status: SSRVersionStatus;
  is_latest: boolean;
  is_default: boolean;
  government_order_no: string;
  order_date: string | null;
  total_items: number;
  checksum: string;
  schema_version: string;
  uploaded_by: number | null;
  uploaded_by_name: string | null;
  approved_by: number | null;
  approved_by_name: string | null;
  created_at: string;
  updated_at: string;
  activated_at: string | null;
  archived_at: string | null;
}

export type SSRScheduleType =
  | 'ssr'
  | 'csr'
  | 'mjp'
  | 'departmental'
  | 'custom';

export type SSRVersionStatus =
  | 'draft'
  | 'under_review'
  | 'active'
  | 'archived'
  | 'superseded'
  | 'rejected';

export interface SSRItem {
  id: number;
  uuid: string;
  item_code: string;
  description: string;
  unit: string;
  rate: number | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  category: string;
  chapter: string;
  subchapter: string;
  metadata_json: Record<string, unknown>;
  is_validated: boolean;
  validation_errors: string[];
  created_at: string;
  updated_at: string;
}

export interface SSRSheet {
  id: number;
  sheet_name: string;
  sheet_index: number;
  max_row: number | null;
  max_column: number | null;
  has_merged_cells: boolean;
  title_rows: number[];
  header_rows: number[];
  data_rows: number[];
  footer_rows: number[];
  merged_cells: MergedCellRange[];
  metadata: Record<string, unknown>;
  created_at: string;
}

export interface MergedCellRange {
  range: string;
  min_row: number;
  max_row: number;
  min_col: number;
  max_col: number;
  value: string;
}

export interface LogEntry {
  timestamp: string;
  level: 'INFO' | 'WARNING' | 'ERROR' | 'SUCCESS';
  message: string;
}

export interface SSRIngestionTask {
  id: number;
  task_type: 'excel' | 'pdf' | 'promotion';
  status: 'pending' | 'processing' | 'completed' | 'failed';
  file_name: string;
  total_items: number;
  processed_items: number;
  valid_items: number;
  invalid_items: number;
  options: Record<string, unknown>;
  error_log: unknown[];
  logs: LogEntry[];
  result_summary: Record<string, unknown>;
  started_at: string | null;
  completed_at: string | null;
  created_at: string;
}

export interface SSRItemStaging {
  id: number;
  item_code: string;
  description: string;
  unit: string;
  rate: number | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  category: string;
  chapter: string;
  subchapter: string;
  raw_row_data: Record<string, unknown>;
  normalized_data: Record<string, unknown>;
  metadata_json: Record<string, unknown>;
  confidence: number;
  review_status: 'pending' | 'reviewed' | 'rejected' | 'promoted';
  validation_errors: string[];
  ai_corrections: Record<string, unknown>;
  source_file_name: string | null;
  sheet_name: string | null;
  page_number: number | null;
  created_at: string;
  updated_at: string;
}

export interface SSRUploadRequest {
  file: File;
  schedule_type: SSRScheduleType;
  department: string;
  region: string;
  version_number: string;
  effective_from: string;
  name: string;
}

export interface PromotionResult {
  promoted: number;
  skipped_duplicates: Array<{ item_code: string; staging_id: number; reason: string }>;
  conflict_items: Array<{ item_code: string; reason: string }>;
  validation_errors: Array<{ item_code: string; errors: unknown }>;
  errors: string[];
}

export interface ExplorerCellData {
  col: number;
  value: string | number | null;
  type: string;
  merged: boolean;
}

export interface ExplorerRowData {
  row_index: number;
  row_type: 'title' | 'header' | 'subheader' | 'data' | 'footer' | 'empty' | 'other';
  cells: ExplorerCellData[];
}

export interface ExplorerSheetData {
  sheet_name: string;
  sheet_index: number;
  total_rows: number;
  headers: Array<{ index: number; name: string; inferred_type: string }>;
  header_row_indices: number[];
  data_start_row: number;
  merged_cells: MergedCellRange[];
  row_types: Record<string, string>;
  rows: ExplorerRowData[];
}

export interface SSRMarkdownPage {
  id: number;
  page_number: number;
  markdown_content: string;
  text_content: string;
  layout_data: Record<string, unknown>;
  table_data: any[];
  page_image: string | null;
  ocr_confidence: number | null;
  has_table: boolean;
  is_continuation: boolean;
  created_at: string;
  updated_at: string;
}

export interface SSRTableBlock {
  id: number;
  table_index: number;
  start_row: number;
  end_row: number;
  start_col: number;
  end_col: number;
  headers: any[];
  column_definitions: any[];
  data_rows: any[];
  confidence: number;
  metadata: Record<string, unknown>;
  created_at: string;
}

export interface SSRExtractedTable {
  id: number;
  table_index: number;
  page_number: number;
  markdown_page?: number;
  title?: string;
  headers: string[];
  rows: Record<string, string | number | null>[];
  raw_markdown: string;
  row_count: number;
  column_count: number;
  confidence: number;
  detected_table_type?: string;
  metadata?: Record<string, unknown>;
  created_at: string;
}

export interface SSRFileDataset {
  id: number;
  source_file: number;
  source_file_name: string;
  name: string;
  description: string;
  status: 'draft' | 'processing' | 'ready' | 'failed' | 'archived';
  status_display: string;
  total_tables: number;
  total_groups: number;
  total_rows: number;
  schema_catalog: Record<string, {
    name: string;
    headers: string[];
    row_count: number;
  }>;
  ai_summary: Record<string, any>;
  metadata: Record<string, any>;
  created_by: number | null;
  created_at: string;
  updated_at: string;
}

export interface SSRTableGroup {
  id: number;
  dataset: number;
  group_key: string;
  display_name: string;
  detected_table_type: string;
  canonical_headers: string[];
  header_aliases: Record<string, string>;
  table_count: number;
  row_count: number;
  confidence: number;
  ai_reasoning: string;
  metadata: Record<string, any>;
  created_at: string;
}

export interface SSRNormalizedTableRow {
  id: number;
  dataset: number;
  table_group: number;
  page_number: number;
  table_index: number;
  row_index: number;
  row_data: Record<string, any>;
  raw_row_data: Record<string, any>;
  item_no: string;
  description: string;
  unit: string;
  rate: number | null;
  confidence: number;
  validation_errors: string[];
  created_at: string;
}
