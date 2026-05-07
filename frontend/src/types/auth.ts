export interface LoginRequest {
  username: string;
  password: string;
}

export interface TokenResponse {
  access: string;
  refresh: string;
}

export interface User {
  id: number;
  username: string;
  email: string;
  role: UserRole;
  department: string;
  phone: string;
  tenant: TenantInfo;
  is_staff: boolean;
  is_superuser: boolean;
}

export type UserRole =
  | 'ADMIN'
  | 'CE'
  | 'SE'
  | 'EE'
  | 'AE'
  | 'JE'
  | 'CONTRACTOR'
  | 'VIEWER';

export interface TenantInfo {
  id: number;
  name: string;
  schema_name: string;
  subdomain?: string;
  tier: string;
  is_active: boolean;
}

export const ROLE_LABELS: Record<UserRole, string> = {
  ADMIN: 'Administrator',
  CE: 'Chief Engineer',
  SE: 'Superintending Engineer',
  EE: 'Executive Engineer',
  AE: 'Assistant Engineer',
  JE: 'Junior Engineer',
  CONTRACTOR: 'Contractor',
  VIEWER: 'Viewer',
};

export function canApprove(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE', 'EE'].includes(role);
}

export function canCreateEstimate(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE', 'EE', 'AE'].includes(role);
}

export function canLockEstimate(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE'].includes(role);
}

export function canUploadSSR(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE'].includes(role);
}
