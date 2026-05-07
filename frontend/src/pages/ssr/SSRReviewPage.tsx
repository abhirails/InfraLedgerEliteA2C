import React, { useState, useCallback } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Checkbox,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Stack,
  Alert,
  Chip,
  LinearProgress,
} from '@mui/material';
import { CheckCircle, Cancel } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import LoadingState from '../../components/common/LoadingState';
import type { SSRItemStaging, SSRVersion, PromotionResult } from '../../types/ssr';

const SSRReviewPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selected, setSelected] = useState<Set<number>>(new Set());
  const [versionId, setVersionId] = useState<number | null>(null);
  const [confirmPromote, setConfirmPromote] = useState(false);
  const [promoteResult, setPromoteResult] = useState<PromotionResult | null>(null);

  const { data: versions } = useQuery({
    queryKey: ['ssr-versions-for-review'],
    queryFn: () => ssrApi.getVersions({ status: 'draft', limit: 50 }),
  });

  const { data: stagingItems, isLoading } = useQuery({
    queryKey: ['ssr-staging-items'],
    queryFn: () => ssrApi.getReviewQueue({ min_confidence: 0.0 }),
  });

  const reviewMutation = useMutation({
    mutationFn: ({ ids, action }: { ids: number[]; action: 'review' | 'reject' }) =>
      ssrApi.bulkReview(ids, action),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ssr-staging-items'] });
      setSelected(new Set());
    },
  });

  const promoteMutation = useMutation({
    mutationFn: () => {
      if (!versionId) throw new Error('Select a target version');
      return ssrApi.bulkPromote(Array.from(selected), versionId);
    },
    onSuccess: (data) => {
      setPromoteResult(data as PromotionResult);
      setConfirmPromote(false);
      queryClient.invalidateQueries({ queryKey: ['ssr-staging-items'] });
      setSelected(new Set());
    },
  });

  const toggleSelect = (id: number) => {
    setSelected((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  const toggleAll = useCallback(() => {
    if (!stagingItems) return;
    if (selected.size === stagingItems.length) {
      setSelected(new Set());
    } else {
      setSelected(new Set(stagingItems.map((i: SSRItemStaging) => i.id)));
    }
  }, [stagingItems, selected.size]);

  const columns = [
    {
      id: 'select',
      label: (
        <Checkbox
          size="small"
          checked={stagingItems ? selected.size === stagingItems.length && stagingItems.length > 0 : false}
          indeterminate={selected.size > 0 && selected.size < (stagingItems?.length || 0)}
          onChange={toggleAll}
        />
      ),
      width: 50,
      render: (row: SSRItemStaging) => (
        <Checkbox
          size="small"
          checked={selected.has(row.id)}
          onChange={() => toggleSelect(row.id)}
        />
      ),
    },
    { id: 'item_code', label: 'Item Code', width: 120 },
    { id: 'description', label: 'Description', minWidth: 250 },
    { id: 'unit', label: 'Unit', width: 60 },
    {
      id: 'rate',
      label: 'Rate',
      align: 'right' as const,
      width: 100,
      render: (row: SSRItemStaging) => (row.rate != null ? `₹${row.rate.toLocaleString()}` : '—'),
    },
    { id: 'category', label: 'Category', width: 120 },
    { id: 'chapter', label: 'Chapter', width: 120 },
    {
      id: 'confidence',
      label: 'Confidence',
      width: 100,
      render: (row: SSRItemStaging) => (
        <LinearProgress
          variant="determinate"
          value={row.confidence * 100}
          color={row.confidence >= 0.8 ? 'success' : row.confidence >= 0.5 ? 'warning' : 'error'}
          sx={{ height: 8, borderRadius: 4 }}
        />
      ),
    },
    {
      id: 'review_status',
      label: 'Status',
      width: 100,
      render: (row: SSRItemStaging) => <StatusChip status={row.review_status} />,
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Review & Promote"
        subtitle="Review staging items and promote to SSR versions"
        breadcrumbs={[{ label: 'SSR Center' }, { label: 'Review & Promote' }]}
        actions={
          <Stack direction="row" spacing={1}>
            <Button
              variant="outlined"
              size="small"
              startIcon={<CheckCircle />}
              disabled={selected.size === 0}
              onClick={() => reviewMutation.mutate({ ids: Array.from(selected), action: 'review' })}
            >
              Mark Reviewed ({selected.size})
            </Button>
            <Button
              variant="outlined"
              size="small"
              color="error"
              startIcon={<Cancel />}
              disabled={selected.size === 0}
              onClick={() => reviewMutation.mutate({ ids: Array.from(selected), action: 'reject' })}
            >
              Reject ({selected.size})
            </Button>
            <Button
              variant="contained"
              size="small"
              disabled={selected.size === 0 || !versionId}
              onClick={() => setConfirmPromote(true)}
            >
              Promote to Version
            </Button>
          </Stack>
        }
      />

      <Card variant="outlined" sx={{ mb: 2, p: 1.5, display: 'flex', gap: 2, alignItems: 'center' }}>
        <FormControl size="small" sx={{ minWidth: 200 }}>
          <InputLabel>Target Version</InputLabel>
          <Select
            value={versionId ?? ''}
            label="Target Version"
            onChange={(e) => setVersionId(Number(e.target.value))}
          >
            {(versions || []).map((v: SSRVersion) => (
              <MenuItem key={v.id} value={v.id}>
                {v.name} ({v.version_number})
              </MenuItem>
            ))}
          </Select>
        </FormControl>

        <Typography variant="caption" color="text.secondary">
          {stagingItems?.length ?? 0} items in review queue • {selected.size} selected
        </Typography>
      </Card>

      {promoteResult && (
        <Alert
          severity="success"
          sx={{ mb: 2 }}
          onClose={() => setPromoteResult(null)}
        >
          Promotion complete. 
          <Box sx={{ mt: 1 }}>
            <Typography variant="caption">
              Promoted: {promoteResult.promoted} •{' '}
              Skipped Duplicates: {promoteResult.skipped_duplicates?.length ?? 0} •{' '}
              Conflicts: {promoteResult.conflict_items?.length ?? 0}
            </Typography>
          </Box>
        </Alert>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={stagingItems || []}
          keyExtractor={(row) => row.id}
        />
      )}

      <ConfirmDialog
        open={confirmPromote}
        title="Confirm Promotion"
        message={`Are you sure you want to promote ${selected.size} items to the selected version? This will make them available for estimates.`}
        confirmLabel="Promote"
        onConfirm={() => promoteMutation.mutate()}
        onCancel={() => setConfirmPromote(false)}
      />
    </Box>
  );
};

export default SSRReviewPage;
