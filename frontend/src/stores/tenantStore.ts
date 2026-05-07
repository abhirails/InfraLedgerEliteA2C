import { create } from 'zustand';
import type { TenantInfo } from '../types/auth';

interface TenantState {
  currentTenant: TenantInfo | null;
  setTenant: (tenant: TenantInfo) => void;
  clearTenant: () => void;
}

export const useTenantStore = create<TenantState>((set) => ({
  currentTenant: null,

  setTenant: (tenant: TenantInfo) => {
    set({ currentTenant: tenant });
  },

  clearTenant: () => {
    set({ currentTenant: null });
  },
}));
