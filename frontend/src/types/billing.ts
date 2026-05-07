export interface MeasurementBook {
  id: number;
  work_order: number;
  project: number | null;
  mb_number: string;
  mb_date: string;
  period_from: string;
  period_to: string;
  location: string;
  total_measurements: number;
  total_quantity: number;
  total_amount: number;
  status: MBStatus;
  verified_by: number | null;
  approved_by: number | null;
  remarks: string;
  items: MBItem[];
  created_at: string;
}

export type MBStatus = 'draft' | 'submitted' | 'verified' | 'approved' | 'rejected';

export interface MBItem {
  id: number;
  measurement_book: number;
  work_order_item: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  previous_quantity: number;
  current_quantity: number;
  cumulative_quantity: number;
  amount: number;
  cumulative_amount: number;
  measurement_type: 'regular' | 'extra' | 'deviation' | 'revision';
  is_ssr_compliant: boolean;
  deviation_percentage: number | null;
  location: string;
}

export interface RABill {
  id: number;
  work_order: number;
  measurement_book: number;
  ra_bill_number: string;
  bill_date: string;
  bill_period: string;
  gross_amount: number;
  deductions: number;
  net_amount: number;
  security_deposit: number;
  income_tax: number;
  gst: number;
  labour_cess: number;
  other_deductions: number;
  paid_amount: number;
  payment_date: string | null;
  status: RABillStatus;
  items: RABillItem[];
  bill_deductions: Deduction[];
  created_at: string;
  period_from?: string;
  period_to?: string;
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
  status: string;
  created_at: string;
}

export type RABillStatus =
  | 'draft'
  | 'submitted'
  | 'checked'
  | 'passed'
  | 'paid'
  | 'rejected';

export interface RABillItem {
  id: number;
  ra_bill: number;
  mb_item: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  amount: number;
  previous_cumulative_quantity: number;
  previous_cumulative_amount: number;
  current_cumulative_quantity: number;
  current_cumulative_amount: number;
  net_amount: number;
}

export interface Deduction {
  id: number;
  deduction_type: 'security' | 'tax' | 'gst' | 'cess' | 'retention' | 'advance' | 'other';
  description: string;
  amount: number;
  percentage: number | null;
  is_applied: boolean;
  is_recoverable: boolean;
}
