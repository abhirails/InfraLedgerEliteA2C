import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Chip,
  IconButton,
  Tooltip,
  Stack,
  Alert,
} from '@mui/material';
import {
  CheckCircle as ActivateIcon,
  Archive as ArchiveIcon,
  Lock as LockIcon,
  Visibility as ViewIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import type { SSRVersion } from '../../types/ssr';
import { canUploadSSR } from '../../types/auth';
import { useAuthStore } from '../../stores/authStore';

const SSRVersionManagerPage: React.FC = () => {
  const queryClient = useQueryClient();
  const { user } = useAuthStore();
  const [confirmAction, setConfirmAction] = useState<{
    id: number;
    action: string;
  } | null>(null);

  const { data: versions, isLoading, isError, refetch } = useQuery({
    queryKey: ['ssr-versions'],
    queryFn: () => ssrApi.getVersions({ limit: 100 }),
  });

  const activateMutation = useMutation({
    mutationFn: (id: number) => ssrApi.activateVersion(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ssr-versions'] });
      setConfirmAction(null);
    },
  });

  const columns = [
    { id: 'name', label: 'Version Name' },
    { id: 'version_number', label: 'Version #' },
    { id: 'department', label: 'Department' },
    { id: 'schedule_type', label: 'Type' },
    { id: 'total_items', label: 'Items', align: 'right' as const },
    { id: 'status', label: 'Status', render: (row: SSRVersion) => <StatusChip status={row.status} /> },
    {
      id: 'is_latest',
      label: 'Latest',
      render: (row: SSRVersion) =>
        row.is_latest ? <Chip label="LATEST" size="small" color="primary" variant="outlined" /> : '',
    },
    {
      id: 'actions',
      label: 'Actions',
      render: (row: SSRVersion) => (
        <Stack direction="row" spacing={0.5}>
          {row.status === 'draft' && canUploadSSR(user?.role || 'VIEWER') && (
            <Tooltip title="Activate Version">
              <IconButton
                size="small"
                color="success"
                onClick={() => setConfirmAction({ id: row.id, action: 'activate' })}
              >
                <ActivateIcon fontSize="small" />
              </IconButton>
            </Tooltip>
          )}
          {row.status === 'active' && (
            <Tooltip title="Immutable — Cannot be modified">
              <LockIcon fontSize="small" color="action" />
            </Tooltip>
          )}
          <Tooltip title="View Details">
            <IconButton size="small" onClick={() => {}}>
              <ViewIcon fontSize="small" />
            </IconButton>
          </Tooltip>
        </Stack>
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="SSR Version Manager"
        subtitle="Manage SSR version lifecycle — draft, activate, archive"
        breadcrumbs={[{ label: 'SSR Center' }, { label: 'Version Manager' }]}
      />

      {isLoading && <LoadingState />}
      {isError && (
        <ErrorState
          message="Failed to load SSR versions"
          onRetry={() => refetch()}
        />
      )}

      {!isLoading && !isError && (
        <>
          {versions?.some((v: SSRVersion) => v.status === 'active') && (
            <Alert severity="info" sx={{ mb: 2 }}>
              Active SSR versions are <strong>immutable</strong>. They cannot be modified
              because they may be referenced by estimates and tenders.
            </Alert>
          )}

          <DataTable
            columns={columns}
            data={versions || []}
            keyExtractor={(row) => row.id}
          />
        </>
      )}

      <ConfirmDialog
        open={!!confirmAction}
        title={`Confirm ${confirmAction?.action}`}
        message={`Are you sure you want to ${confirmAction?.action} this SSR version? This action may affect existing estimates.`}
        confirmLabel={confirmAction?.action === 'activate' ? 'Activate' : 'Confirm'}
        confirmColor="primary"
        onConfirm={() => {
          if (confirmAction?.action === 'activate') {
            activateMutation.mutate(confirmAction.id);
          }
        }}
        onCancel={() => setConfirmAction(null)}
      />
    </Box>
  );
};

export default SSRVersionManagerPage;
