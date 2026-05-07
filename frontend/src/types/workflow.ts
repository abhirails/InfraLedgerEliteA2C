export interface ApprovalWorkflow {
  id: number;
  name: string;
  workflow_type: string;
  department: string;
  project_type: string;
  is_active: boolean;
  approval_steps: ApprovalStepConfig[];
  created_at: string;
}

export interface ApprovalStepConfig {
  approver_role: string;
  auto_approve: boolean;
  timeout_days: number;
}

export interface ApprovalInstance {
  id: number;
  workflow: number;
  workflow_name: string;
  content_type: number;
  content_type_name: string;
  object_id: number;
  current_step: number;
  current_status: ApprovalStatus;
  current_approver: number | null;
  submitted_at: string;
  last_action_at: string;
  completed_at: string | null;
  remarks: string;
  steps: ApprovalStepDetail[];
}

export type ApprovalStatus =
  | 'pending'
  | 'approved'
  | 'rejected'
  | 'escalated'
  | 'returned';

export interface ApprovalStepDetail {
  id: number;
  step_number: number;
  approver_role: string;
  approver_user: number | null;
  approver_user_name: string | null;
  status: ApprovalStatus;
  decision_date: string | null;
  remarks: string;
}

export interface Notification {
  id: number;
  notification_type: 'approval' | 'reminder' | 'status' | 'comment' | 'escalation';
  title: string;
  message: string;
  is_read: boolean;
  priority: number;
  action_url: string;
  action_label: string;
  created_at: string;
}
