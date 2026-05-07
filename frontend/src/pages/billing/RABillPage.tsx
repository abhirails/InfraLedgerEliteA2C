import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Stack,
  Alert,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingApi } from '../../services/billingApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { RABill } from '../../types/billing';

const RABillPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedMBId, setSelectedMBId] = useState<number | null>(null);

  const { data: raBills, isLoading } = useQuery({
    queryKey: ['ra-bills'],
    queryFn: () => billingApi.getRABills({ limit: 100 }),
  });

  const { data: measurementBooks } = useQuery({
    queryKey: ['mbs-for-ra'],
    queryFn: () => billingApi.getMeasurementBooks({ limit: 50 }),
  });

  const createRABillMutation = useMutation({
    mutationFn: () => {
      if (!selectedMBId) throw new Error('Select a measurement book');
      return billingApi.createRABill(selectedMBId);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ra-bills'] });
      setSelectedMBId(null);
    },
  });

  const columns = [
    { id: 'ra_bill_number', label: 'RA Bill #', width: 140 },
    { id: 'bill_period', label: 'Period', minWidth: 180, render: (row: RABill) => row.period_from && row.period_to ? `${row.period_from} to ${row.period_to}` : '—' },
    {
      id: 'gross_amount',
      label: 'Gross',
      align: 'right' as const,
      width: 120,
      render: (row: RABill) => `₹${(row.gross_amount || 0).toLocaleString()}`,
    },
    {
      id: 'deductions',
      label: 'Deductions',
      align: 'right' as const,
      width: 120,
      render: (row: RABill) => `₹${(row.deductions || 0).toLocaleString()}`,
    },
    {
      id: 'net_amount',
      label: 'Net Payable',
      align: 'right' as const,
      width: 130,
      render: (row: RABill) => (
        <Typography fontWeight={600} color="primary">
          ₹{(row.net_amount || 0).toLocaleString()}
        </Typography>
      ),
    },
    {
      id: 'status',
      label: 'Status',
      width: 110,
      render: (row: RABill) => <StatusChip status={row.status} />,
    },
  ];

  const approvedMBs = measurementBooks?.filter((mb) => mb.status === 'approved') || [];

  return (
    <Box>
      <PageHeader
        title="RA Bills"
        subtitle="Create Running Account bills from approved measurement books"
        breadcrumbs={[{ label: 'Billing' }, { label: 'RA Bills' }]}
        actions={
          <FormControl size="small" sx={{ minWidth: 250 }}>
            <InputLabel>Create from MB</InputLabel>
            <Select
              value={selectedMBId ?? ''}
              label="Create from MB"
              onChange={(e) => setSelectedMBId(Number(e.target.value))}
            >
              {approvedMBs.map((mb) => (
                <MenuItem key={mb.id} value={mb.id}>
                  {mb.mb_number} — ₹{(mb.total_amount || 0).toLocaleString()}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
        }
      />

      {selectedMBId && (
        <Card variant="outlined" sx={{ mb: 2, p: 2 }}>
          <Stack direction="row" spacing={2} alignItems="center">
            <Typography variant="body2">
              Create RA Bill from selected measurement book?
            </Typography>
            <Button
              variant="contained"
              size="small"
              onClick={() => createRABillMutation.mutate()}
              disabled={createRABillMutation.isPending}
            >
              {createRABillMutation.isPending ? 'Creating...' : 'Create RA Bill'}
            </Button>
            <Button variant="outlined" size="small" onClick={() => setSelectedMBId(null)}>
              Cancel
            </Button>
          </Stack>
        </Card>
      )}

      {createRABillMutation.isSuccess && (
        <Alert severity="success" sx={{ mb: 2 }}>
          RA Bill created successfully.
        </Alert>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={raBills || []}
          keyExtractor={(row) => row.id}
        />
      )}
    </Box>
  );
};

export default RABillPage;
