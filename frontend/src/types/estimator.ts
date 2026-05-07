export interface ProjectEstimate {
  id: number;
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
  status: string;
  status_display: string;
  prepared_by: number;
  checked_by?: number;
  approved_by?: number;
  remarks: string;
  revision_notes: string;
  ssr_version: number;
  ssr_version_name: string;
  boq_items: BOQItem[];
  quantity_calculations: any[];
  documents: any[];
  created_at: string;
  updated_at: string;
}

export interface BOQItem {
  id?: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  labour_rate?: number;
  material_rate?: number;
  machinery_rate?: number;
  chapter?: string;
  subchapter?: string;
  category?: string;
  is_ssr_based: boolean;
  ssr_item?: number;
  remarks?: string;
  metadata?: any;
}

export interface SSRVersion {
  id: number;
  name: string;
  version_number: number;
  is_active: boolean;
  created_at: string;
}
