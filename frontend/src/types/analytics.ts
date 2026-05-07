export interface DashboardStats {
  tenants: number;
  tenders: number;
  estimates: number;
  active_ssr_versions: number;
}

export interface BudgetVsActual {
  project_name: string;
  budget: number;
  actual: number;
}

export interface RateTrend {
  category: string;
  year: number;
  avg_rate: number;
  growth_pct: number;
}
