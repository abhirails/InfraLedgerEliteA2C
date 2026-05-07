export interface Tender {
  id: number;
  tenant: number;
  estimate: number;
  tender_number: string;
  title: string;
  department: string;
  location: string;
  work_description: string;
  publish_date: string | null;
  bid_opening_date: string | null;
  bid_closing_date: string | null;
  completion_deadline: string | null;
  estimated_amount: number;
  earnest_money: number;
  security_deposit: number;
  bid_value: number | null;
  status: TenderStatus;
  is_ssr_based: boolean;
  terms_conditions: Record<string, unknown>;
  special_conditions: Record<string, unknown>;
  metadata: Record<string, unknown>;
  items: TenderItem[];
  created_at: string;
  updated_at: string;
  bids?: Bid[];
}

export type TenderStatus =
  | 'draft'
  | 'published'
  | 'bidding'
  | 'evaluation'
  | 'awarded'
  | 'cancelled';

export interface TenderItem {
  id: number;
  tender: number;
  boq_item: number;
  item_number: string;
  description: string;
  unit: string;
  estimated_quantity: number;
  estimated_rate: number;
  estimated_amount: number;
  ssr_item: number | null;
  ssr_rate: number | null;
  min_rate: number | null;
  max_rate: number | null;
}

export interface Contractor {
  id: number;
  contractor_code: string;
  name: string;
  type: string;
  registration_number: string;
  pan_number: string;
  gstin: string;
  class_category: string;
  work_category: string;
  financial_limit: number | null;
  performance_score: number;
  is_blacklisted: boolean;
}

export interface Bid {
  id: number;
  tender: number;
  contractor: number;
  bid_number: string;
  bid_amount: number;
  bid_date: string;
  status: BidStatus;
  evaluation_score: number | null;
  ranking: number | null;
  items: BidItem[];
  created_at: string;
  contractor_name?: string;
  contractor_id?: number;
}

export type BidStatus =
  | 'draft'
  | 'submitted'
  | 'under_evaluation'
  | 'qualified'
  | 'disqualified'
  | 'awarded'
  | 'rejected';

export interface BidItem {
  id: number;
  bid: number;
  tender_item: number;
  bid_rate: number;
  bid_quantity: number;
  bid_amount: number;
  is_compliant: boolean;
}

export interface WorkOrder {
  id: number;
  tender: number;
  bid: number;
  contractor: number;
  work_order_number: string;
  order_date: string;
  work_order_amount: number;
  security_deposit: number;
  completion_period: number;
  status: WorkOrderStatus;
  created_at: string;
}

export type WorkOrderStatus =
  | 'draft'
  | 'issued'
  | 'accepted'
  | 'commenced'
  | 'completed'
  | 'terminated';

export interface ComparativeStatement {
  id: number;
  tender: number;
  statement_number: string;
  prepared_date: string;
  l1_bid: number | null;
  l2_bid: number | null;
  l3_bid: number | null;
  amount_saving: number | null;
  percentage_saving: number | null;
  recommended_bid: number | null;
  recommendation_notes: string;
}
