import React, { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Stack,
  Button,
  Alert,
  Divider,
  Paper,
  alpha,
  IconButton,
  Tooltip,
  Chip,
} from '@mui/material';
import { 
  Lock as LockIcon, 
  ArrowBack as BackIcon, 
  PrintOutlined as PrintIcon,
  ShareOutlined as ShareIcon,
  HistoryOutlined as HistoryIcon,
  VerifiedUserOutlined as VerifiedIcon,
  DescriptionOutlined as DocIcon,
  LocalShippingOutlined as LogisticsIcon,
  AccountTreeOutlined as WorkflowIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import type { ProjectEstimate, BOQItem } from '../../types/estimate';

const EstimateDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [lockDialogOpen, setLockDialogOpen] = useState(false);

  const { data: estimate, isLoading, isError, refetch } = useQuery({
    queryKey: ['estimate', id],
    queryFn: () => estimateApi.getEstimate(Number(id)),
    enabled: !!id,
  });

  const lockMutation = useMutation({
    mutationFn: () =>
      estimateApi.lockEstimate(Number(id), 'EE', 'Locking estimate after approval'),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['estimate', id] });
      setLockDialogOpen(false);
    },
  });

  if (isLoading) return <LoadingState />;
  if (isError || !estimate) return <ErrorState onRetry={() => refetch()} />;

  const boqColumns = [
    { id: 'item_number', label: 'Item #', width: 80, render: (row: BOQItem) => <Typography variant="caption" sx={{ fontWeight: 700 }}>{row.item_number}</Typography> },
    { id: 'description', label: 'Description', minWidth: 350, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontSize: '0.8125rem' }}>{row.description}</Typography> },
    { id: 'unit', label: 'Unit', width: 80 },
    { id: 'rate', label: 'Rate', align: 'right' as const, width: 120, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 600 }}>₹{row.rate?.toLocaleString()}</Typography> },
    { id: 'quantity', label: 'Quantity', align: 'right' as const, width: 100, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 600 }}>{row.quantity}</Typography> },
    { id: 'total_amount', label: 'Line Total', align: 'right' as const, width: 140, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 800, color: 'primary.main' }}>₹{row.total_amount?.toLocaleString()}</Typography> },
    {
      id: 'is_ssr_based',
      label: 'Origin',
      width: 100,
      render: (row: BOQItem) => row.is_ssr_based ? (
        <Chip label="SSR Master" size="small" sx={{ fontSize: '0.625rem', fontWeight: 800, backgroundColor: alpha('#2563eb', 0.1), color: 'primary.main' }} />
      ) : (
        <Chip label="Manual" size="small" sx={{ fontSize: '0.625rem', fontWeight: 800 }} />
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title={estimate.title}
        subtitle={`System ID: ${estimate.estimate_number} • Revision: v${estimate.version}`}
        breadcrumbs={[
          { label: 'Estimates', href: '/estimates' },
          { label: estimate.estimate_number },
        ]}
        actions={
          <Stack direction="row" spacing={1.5}>
            <Tooltip title="Export PDF">
              <IconButton size="small"><PrintIcon fontSize="small" /></IconButton>
            </Tooltip>
            <Tooltip title="Share Link">
              <IconButton size="small"><ShareIcon fontSize="small" /></IconButton>
            </Tooltip>
            {!estimate.is_locked && estimate.status === 'approved' && (
              <Button
                variant="contained"
                startIcon={<LockIcon />}
                onClick={() => setLockDialogOpen(true)}
                sx={{ borderRadius: 2 }}
              >
                Promote to Ledger
              </Button>
            )}
            <Button
              variant="outlined"
              startIcon={<BackIcon />}
              onClick={() => navigate('/estimates')}
              sx={{ borderRadius: 2 }}
            >
              Exit
            </Button>
          </Stack>
        }
      />

      {estimate.is_locked && (
        <Alert 
          severity="success" 
          icon={<VerifiedIcon />}
          sx={{ mb: 4, borderRadius: 3, border: '1px solid', borderColor: 'success.light' }}
        >
          <strong>Governance Active:</strong> This estimate is cryptographically locked in the InfraLedger. Any modifications require a formal revision chain.
        </Alert>
      )}

      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} lg={8}>
          <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', backgroundColor: '#f8fafc', display: 'flex', alignItems: 'center', gap: 1.5 }}>
              <DocIcon color="primary" fontSize="small" />
              <Typography variant="subtitle2" sx={{ fontWeight: 800 }}>Project Specification</Typography>
            </Box>
            <CardContent sx={{ p: 3 }}>
              <Grid container spacing={4}>
                <Grid item xs={12} md={6}>
                  <Stack spacing={2.5}>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Departmental Jurisdiction</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.department || '—'}</Typography>
                    </Box>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Site Location</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.location || '—'}</Typography>
                    </Box>
                  </Stack>
                </Grid>
                <Grid item xs={12} md={6}>
                  <Stack spacing={2.5}>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Execution Authority</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.estimate_type} - Public Works</Typography>
                    </Box>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                       <Box>
                        <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Current Status</Typography>
                        <Box sx={{ mt: 0.5 }}>
                          <StatusChip status={estimate.status} label={estimate.status_display} />
                        </Box>
                      </Box>
                      <Divider orientation="vertical" flexItem sx={{ height: 40, my: 'auto' }} />
                      <Box>
                        <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Ledger Lock</Typography>
                        <Typography variant="body1" sx={{ fontWeight: 800, color: estimate.is_locked ? 'success.main' : 'warning.main' }}>
                          {estimate.is_locked ? 'VERIFIED' : 'PENDING'}
                        </Typography>
                      </Box>
                    </Box>
                  </Stack>
                </Grid>
              </Grid>
            </CardContent>
          </Paper>
        </Grid>

        <Grid item xs={12} lg={4}>
          <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden', height: '100%' }}>
             <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', backgroundColor: '#f8fafc', display: 'flex', alignItems: 'center', gap: 1.5 }}>
              <HistoryIcon color="primary" fontSize="small" />
              <Typography variant="subtitle2" sx={{ fontWeight: 800 }}>Financial Summary</Typography>
            </Box>
            <CardContent sx={{ p: 3 }}>
              <Stack spacing={2}>
                {[
                  { label: 'Engineering Base', value: estimate.total_amount },
                  { label: 'Labour Welfare Cess', value: estimate.labour_cess },
                  { label: 'Goods & Services Tax', value: estimate.gst },
                  { label: 'Project Contingencies', value: estimate.contingency },
                  { label: 'Resource Royalty', value: estimate.royalty },
                ].map((row) => (
                  <Box key={row.label} sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">{row.label}</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>₹{(row.value || 0).toLocaleString()}</Typography>
                  </Box>
                ))}
                <Divider sx={{ my: 1 }} />
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end' }}>
                  <Typography variant="subtitle1" sx={{ fontWeight: 800 }}>Net Valuation</Typography>
                  <Typography variant="h5" color="primary" sx={{ fontWeight: 900 }}>
                    ₹{(estimate.net_amount || 0).toLocaleString()}
                  </Typography>
                </Box>
              </Stack>
            </CardContent>
          </Paper>
        </Grid>
      </Grid>

      <Box sx={{ mb: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <Typography variant="h6" sx={{ fontWeight: 800 }}>
          Bill of Quantities (BOQ) <Typography component="span" variant="caption" color="text.secondary">({estimate.boq_items?.length || 0} Registered Items)</Typography>
        </Typography>
        <Stack direction="row" spacing={1}>
           <Button size="small" startIcon={<LogisticsIcon />} variant="outlined" sx={{ borderRadius: 2 }}>Material Schedule</Button>
           <Button size="small" startIcon={<WorkflowIcon />} variant="outlined" sx={{ borderRadius: 2 }}>Audit Trail</Button>
        </Stack>
      </Box>

      <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
        <DataTable
          columns={boqColumns}
          data={estimate.boq_items || []}
          keyExtractor={(row) => row.id}
        />
      </Paper>

      <ConfirmDialog
        open={lockDialogOpen}
        title="Promote to Engineering Ledger"
        message="Locking this estimate will generate a cryptographically verifiable record in the system. The data will become immutable and serve as the baseline for the Tender process. Proceed with Ledger Promotion?"
        confirmLabel="Promote & Lock"
        confirmColor="primary"
        onConfirm={() => lockMutation.mutate()}
        onCancel={() => setLockDialogOpen(false)}
      />
    </Box>
  );
};

export default EstimateDetailPage;
