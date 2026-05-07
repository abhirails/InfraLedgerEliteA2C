import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Alert,
  CircularProgress,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import type { Tender, Bid } from '../../types/tender';

const BidEvaluationPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedTenderId, setSelectedTenderId] = useState<number | null>(null);

  const { data: tenders } = useQuery({
    queryKey: ['tenders-for-eval'],
    queryFn: () => tenderApi.getTenders({ status: 'evaluation', limit: 50 }),
  });

  const evaluateMutation = useMutation({
    mutationFn: (tenderId: number) => tenderApi.evaluateBids(tenderId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tenders-for-eval'] });
    },
  });

  const bidColumns = [
    { id: 'bid_number', label: 'Bid #', width: 130 },
    { id: 'contractor', label: 'Contractor', width: 200, render: (row: Bid) => row.contractor_name || row.contractor },
    {
      id: 'bid_amount',
      label: 'Bid Amount',
      align: 'right' as const,
      width: 140,
      render: (row: Bid) => `₹${(row.bid_amount || 0).toLocaleString()}`,
    },
    {
      id: 'evaluation_score',
      label: 'Score',
      align: 'right' as const,
      width: 80,
      render: (row: Bid) => row.evaluation_score?.toFixed(1) || '—',
    },
    {
      id: 'ranking',
      label: 'Rank',
      align: 'right' as const,
      width: 70,
      render: (row: Bid) =>
        row.ranking ? (row.ranking === 1 ? '🥇' : row.ranking === 2 ? '🥈' : row.ranking === 3 ? '🥉' : `#${row.ranking}`) : '—',
    },
    {
      id: 'status',
      label: 'Status',
      width: 120,
      render: (row: Bid) => <StatusChip status={row.status} />,
    },
  ];

  const selectedTender = tenders?.find((t: Tender) => t.id === selectedTenderId);

  return (
    <Box>
      <PageHeader
        title="Bid Evaluation"
        subtitle="Evaluate and compare bids for tenders under evaluation"
        breadcrumbs={[{ label: 'Tenders' }, { label: 'Bid Evaluation' }]}
        actions={
          selectedTenderId ? (
            <Button
              variant="contained"
              onClick={() => evaluateMutation.mutate(selectedTenderId)}
              disabled={evaluateMutation.isPending}
            >
              {evaluateMutation.isPending ? <CircularProgress size={20} /> : 'Run Evaluation'}
            </Button>
          ) : undefined
        }
      />

      <Card variant="outlined" sx={{ mb: 3, p: 2 }}>
        <FormControl size="small" sx={{ minWidth: 300 }}>
          <InputLabel>Select Tender for Evaluation</InputLabel>
          <Select
            value={selectedTenderId ?? ''}
            label="Select Tender for Evaluation"
            onChange={(e) => setSelectedTenderId(Number(e.target.value))}
          >
            {(tenders || []).map((t: Tender) => (
              <MenuItem key={t.id} value={t.id}>
                {t.tender_number} — {t.title}
              </MenuItem>
            ))}
          </Select>
        </FormControl>
      </Card>

      {evaluateMutation.isSuccess && (
        <Alert severity="success" sx={{ mb: 2 }}>
          Bid evaluation completed successfully. Review the results below.
        </Alert>
      )}

      {selectedTender && (
        <>
          <Typography variant="subtitle2" sx={{ mb: 1 }}>
            Bids for {selectedTender.title}
          </Typography>
          <DataTable
            columns={bidColumns}
            data={selectedTender.bids || []}
            keyExtractor={(row) => row.id}
          />
        </>
      )}

      {!selectedTenderId && (
        <Card variant="outlined" sx={{ p: 4, textAlign: 'center' }}>
          <Typography color="text.secondary">
            Select a tender to view and evaluate bids.
          </Typography>
        </Card>
      )}
    </Box>
  );
};

export default BidEvaluationPage;
