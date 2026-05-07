import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Stack,
  Button,
  Divider,
} from '@mui/material';
import { ArrowBack } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import type { Tender, TenderItem } from '../../types/tender';

const TenderDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const { data: tender, isLoading, isError, refetch } = useQuery({
    queryKey: ['tender', id],
    queryFn: () => tenderApi.getTender(Number(id)),
    enabled: !!id,
  });

  if (isLoading) return <LoadingState />;
  if (isError || !tender) return <ErrorState onRetry={() => refetch()} />;

  const itemColumns = [
    { id: 'item_number', label: '#', width: 60 },
    { id: 'description', label: 'Description', minWidth: 250 },
    { id: 'unit', label: 'Unit', width: 60 },
    { id: 'estimated_quantity', label: 'Est. Qty', align: 'right' as const, width: 90 },
    { id: 'estimated_rate', label: 'Est. Rate', align: 'right' as const, width: 100, render: (row: TenderItem) => `₹${row.estimated_rate?.toLocaleString()}` },
    { id: 'estimated_amount', label: 'Amount', align: 'right' as const, width: 120, render: (row: TenderItem) => `₹${row.estimated_amount?.toLocaleString()}` },
  ];

  return (
    <Box>
      <PageHeader
        title={tender.title}
        subtitle={tender.tender_number}
        breadcrumbs={[
          { label: 'Tenders', href: '/tenders' },
          { label: tender.tender_number },
        ]}
        actions={
          <Button variant="outlined" startIcon={<ArrowBack />} onClick={() => navigate('/tenders')}>
            Back
          </Button>
        }
      />

      <Grid container spacing={2} sx={{ mb: 3 }}>
        <Grid item xs={12} md={8}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Tender Details</Typography>
              <Grid container spacing={2}>
                <Grid item xs={6}>
                  <Typography variant="caption" color="text.secondary">Department</Typography>
                  <Typography variant="body2">{tender.department}</Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="caption" color="text.secondary">Location</Typography>
                  <Typography variant="body2">{tender.location || '—'}</Typography>
                </Grid>
                <Grid item xs={12}>
                  <Typography variant="caption" color="text.secondary">Work Description</Typography>
                  <Typography variant="body2">{tender.work_description || '—'}</Typography>
                </Grid>
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Financials</Typography>
              <Stack spacing={0.5}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Estimated</Typography>
                  <Typography variant="body2">₹{(tender.estimated_amount || 0).toLocaleString()}</Typography>
                </Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Earnest Money</Typography>
                  <Typography variant="body2">₹{(tender.earnest_money || 0).toLocaleString()}</Typography>
                </Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Security Deposit</Typography>
                  <Typography variant="body2">₹{(tender.security_deposit || 0).toLocaleString()}</Typography>
                </Box>
                <Divider sx={{ my: 0.5 }} />
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Status</Typography>
                  <StatusChip status={tender.status} />
                </Box>
              </Stack>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Typography variant="subtitle2" sx={{ mb: 1 }}>
        Tender Items ({tender.items?.length || 0})
      </Typography>
      <DataTable columns={itemColumns} data={tender.items || []} keyExtractor={(row) => row.id} />
    </Box>
  );
};

export default TenderDetailPage;
