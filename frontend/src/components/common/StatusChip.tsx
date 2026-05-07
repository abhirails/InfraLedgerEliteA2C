import React from 'react';
import { Chip, alpha } from '@mui/material';

const STATUS_CONFIG: Record<string, { color: string; label?: string }> = {
  draft: { color: '#64748b', label: 'Draft' },
  pending: { color: '#f59e0b', label: 'Pending' },
  submitted: { color: '#0ea5e9', label: 'Submitted' },
  under_review: { color: '#8b5cf6', label: 'Under Review' },
  active: { color: '#10b981', label: 'Active' },
  approved: { color: '#10b981', label: 'Approved' },
  locked: { color: '#6366f1', label: 'Locked' },
  completed: { color: '#10b981', label: 'Completed' },
  rejected: { color: '#ef4444', label: 'Rejected' },
  failed: { color: '#ef4444', label: 'Failed' },
  cancelled: { color: '#94a3b8', label: 'Cancelled' },
  archived: { color: '#475569', label: 'Archived' },
  superseded: { color: '#d946ef', label: 'Superseded' },
  processing: { color: '#3b82f6', label: 'Processing' },
  published: { color: '#10b981', label: 'Published' },
  bidding: { color: '#3b82f6', label: 'Bidding' },
  evaluation: { color: '#f59e0b', label: 'Evaluation' },
  awarded: { color: '#10b981', label: 'Awarded' },
  paid: { color: '#10b981', label: 'Paid' },
  passed: { color: '#10b981', label: 'Passed' },
  checked: { color: '#3b82f6', label: 'Checked' },
  verified: { color: '#3b82f6', label: 'Verified' },
  promoted: { color: '#10b981', label: 'Promoted' },
  reviewed: { color: '#3b82f6', label: 'Reviewed' },
};

interface StatusChipProps {
  status: string;
  label?: string;
  size?: 'small' | 'medium';
}

const StatusChip: React.FC<StatusChipProps> = ({ status, label, size = 'small' }) => {
  const normalizedStatus = status?.toLowerCase() || 'unknown';
  const config = STATUS_CONFIG[normalizedStatus] || { color: '#94a3b8' };
  const displayLabel = label || config.label || normalizedStatus.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());

  return (
    <Chip
      label={displayLabel}
      size={size}
      sx={{
        backgroundColor: alpha(config.color, 0.1),
        color: config.color,
        border: `1px solid ${alpha(config.color, 0.2)}`,
        fontWeight: 700,
        fontSize: size === 'small' ? '0.625rem' : '0.75rem',
        textTransform: 'uppercase',
        letterSpacing: '0.025em',
        height: size === 'small' ? 22 : 28,
        '& .MuiChip-label': {
          px: 1,
        },
      }}
    />
  );
};

export default StatusChip;
