import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { Tender } from '../../types/tender';

const TenderListPage: React.FC = () => {
  const navigate = useNavigate();

  const { data: tenders, isLoading } = useQuery({
    queryKey: ['tenders'],
    queryFn: () => tenderApi.getTenders({ limit: 100 }),
  });

  const columns = [
    { id: 'tender_number', label: 'Tender #', width: 150 },
    { id: 'title', label: 'Title', minWidth: 250 },
    { id: 'department', label: 'Department', width: 120 },
    {
      id: 'estimated_amount',
      label: 'Est. Amount',
      align: 'right' as const,
      width: 140,
      render: (row: Tender) =>
        row.estimated_amount ? `₹${row.estimated_amount.toLocaleString()}` : '—',
    },
    {
      id: 'status',
      label: 'Status',
      width: 120,
      render: (row: Tender) => <StatusChip status={row.status} />,
    },
    {
      id: 'is_ssr_based',
      label: 'SSR',
      width: 60,
      render: (row: Tender) => (row.is_ssr_based ? '✓' : '—'),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Tenders"
        subtitle="Manage tenders, bids, and work orders"
        breadcrumbs={[{ label: 'Tenders' }, { label: 'List' }]}
      />

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={tenders || []}
          keyExtractor={(row) => row.id}
          onRowClick={(row) => navigate(`/tenders/${row.id}`)}
        />
      )}
    </Box>
  );
};

export default TenderListPage;
