export interface ProjectEstimate {
  id: number;
  uuid: string;
  estimate_number: string;
  version: number;
  title: string;
  location: string;
  department: string;
  estimate_type: string;
  funding_source: string;
  scheme: string;
  total_amount: number;
  labour_cess: number;
  gst: number;
  contingency: number;
  royalty: number;
  other_charges: number;
  net_amount: number;
  status: EstimateStatus;
  status_display: string;
  is_locked: boolean;
  ssr_version: number;
  ssr_version_name: string;
  created_by_name: string | null;
  boq_items: BOQItem[];
  financial_policy: number | null;
  created_at: string;
  updated_at: string;
}

export type EstimateStatus =
  | 'draft'
  | 'submitted'
  | 'under_review'
  | 'approved'
  | 'locked'
  | 'rejected'
  | 'superseded';

export interface BOQItem {
  id: number;
  uuid: string;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  is_ssr_based: boolean;
  ssr_item: number | null;
  ssr_item_code: string | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  original_ssr_rate: number | null;
  is_rate_locked: boolean;
  remarks: string;
  metadata: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

export interface CreateEstimateRequest {
  title: string;
  location: string;
  department: string;
  estimate_type: string;
  funding_source: string;
  scheme: string;
  ssr_version: number;
}

export interface AddBOQItemRequest {
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  is_ssr_based: boolean;
  ssr_item?: number;
  remarks?: string;
}

export interface FinancialSummary {
  base_amount: number;
  labour_cess: number;
  gst: number;
  contingency: number;
  royalty: number;
  other_charges: number;
  net_amount: number;
}
