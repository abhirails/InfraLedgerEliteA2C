import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Button, Paper, Typography, Stack, alpha } from '@mui/material';
import { 
  Add as AddIcon, 
  LockOutlined as LockIcon,
  Search as SearchIcon,
  FilterList as FilterIcon,
  DownloadOutlined as ExportIcon,
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { ProjectEstimate } from '../../types/estimate';

const EstimateListPage: React.FC = () => {
  const navigate = useNavigate();

  const { data: estimates, isLoading } = useQuery({
    queryKey: ['estimates'],
    queryFn: () => estimateApi.getEstimates({ limit: 100 }),
  });

  const columns = [
    { 
      id: 'estimate_number', 
      label: 'Estimate ID', 
      width: 140,
      render: (row: ProjectEstimate) => (
        <Typography variant="body2" sx={{ fontWeight: 800, color: 'primary.main', fontFamily: '"Roboto Mono", monospace', fontSize: '0.75rem' }}>
          {row.estimate_number}
        </Typography>
      )
    },
    { 
      id: 'title', 
      label: 'Project Title', 
      minWidth: 250,
      render: (row: ProjectEstimate) => (
        <Box>
          <Typography variant="body2" sx={{ fontWeight: 600 }}>{row.title}</Typography>
          <Typography variant="caption" color="text.secondary">{row.department}</Typography>
        </Box>
      )
    },
    { id: 'version', label: 'Rev', width: 60, align: 'center' as const, render: (row: ProjectEstimate) => `v${row.version}` },
    {
      id: 'total_amount',
      label: 'Base Val.',
      align: 'right' as const,
      width: 130,
      render: (row: ProjectEstimate) =>
        row.total_amount ? (
          <Typography variant="body2" sx={{ fontWeight: 500 }}>
            ₹{row.total_amount.toLocaleString()}
          </Typography>
        ) : '—',
    },
    {
      id: 'net_amount',
      label: 'Net Amount',
      align: 'right' as const,
      width: 130,
      render: (row: ProjectEstimate) =>
        row.net_amount ? (
          <Typography variant="body2" sx={{ fontWeight: 700, color: 'slate.900' }}>
            ₹{row.net_amount.toLocaleString()}
          </Typography>
        ) : '—',
    },
    {
      id: 'status',
      label: 'Governance Status',
      width: 150,
      render: (row: ProjectEstimate) => (
        <Stack direction="row" spacing={1} alignItems="center">
          <StatusChip status={row.status} label={row.status_display} />
          {row.is_locked && (
            <LockIcon sx={{ fontSize: 14, color: 'success.main' }} />
          )}
        </Stack>
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Project Estimates"
        subtitle="Repository of engineering estimates, BOQ datasets, and structural valuations"
        breadcrumbs={[{ label: 'Estimates' }, { label: 'Registry' }]}
        actions={
          <Stack direction="row" spacing={1.5}>
            <Button
              variant="outlined"
              size="small"
              startIcon={<ExportIcon />}
              sx={{ borderRadius: 2 }}
            >
              Export Registry
            </Button>
            <Button
              variant="contained"
              size="small"
              startIcon={<AddIcon />}
              onClick={() => navigate('/estimates/create')}
              sx={{ borderRadius: 2 }}
            >
              Create Estimate
            </Button>
          </Stack>
        }
      />

      <Paper variant="outlined" sx={{ mb: 3, p: 2, borderRadius: 3, display: 'flex', gap: 2, alignItems: 'center', backgroundColor: alpha('#f8fafc', 0.5) }}>
        <SearchIcon sx={{ color: 'text.disabled' }} fontSize="small" />
        <Typography variant="body2" color="text.secondary" sx={{ flexGrow: 1 }}>Filter by department, scheme, or estimate ID...</Typography>
        <Button size="small" startIcon={<FilterIcon />} variant="text">Advanced Filters</Button>
      </Paper>

      {isLoading ? (
        <LoadingState message="Fetching estimate registry..." />
      ) : (
        <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
          <DataTable
            columns={columns}
            data={estimates || []}
            keyExtractor={(row) => row.id}
            onRowClick={(row) => navigate(`/estimates/${row.id}`)}
          />
        </Paper>
      )}

      {!isLoading && estimates?.length === 0 && (
        <Box sx={{ p: 10, textAlign: 'center' }}>
          <Typography variant="h6" color="text.disabled" gutterBottom>No estimates found</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>Initialize your project pipeline by creating your first estimate.</Typography>
          <Button variant="contained" onClick={() => navigate('/estimates/create')}>Create Estimate</Button>
        </Box>
      )}
    </Box>
  );
};

export default EstimateListPage;
