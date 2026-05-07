import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  Stack,
  TextField,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Tabs,
  Tab,
} from '@mui/material';
import { CheckCircle, Cancel } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { workflowApi } from '../../services/workflowApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { ApprovalInstance } from '../../types/workflow';

const ApprovalDashboardPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [statusFilter, setStatusFilter] = useState('pending');
  const [actionDialog, setActionDialog] = useState<{
    instanceId: number;
    decision: string;
  } | null>(null);
  const [remarks, setRemarks] = useState('');

  const { data: approvals, isLoading } = useQuery({
    queryKey: ['my-approvals', statusFilter],
    queryFn: () => workflowApi.getMyApprovals(statusFilter),
  });

  const processMutation = useMutation({
    mutationFn: ({
      instanceId,
      decision,
      remarks,
    }: {
      instanceId: number;
      decision: string;
      remarks: string;
    }) => workflowApi.processApproval(instanceId, decision as 'approved' | 'rejected' | 'return', remarks),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-approvals'] });
      setActionDialog(null);
      setRemarks('');
    },
  });

  const columns = [
    { id: 'workflow_name', label: 'Workflow', width: 180 },
    { id: 'content_type_name', label: 'Type', width: 120 },
    { id: 'object_id', label: 'Ref #', width: 80 },
    {
      id: 'current_status',
      label: 'Status',
      width: 110,
      render: (row: ApprovalInstance) => <StatusChip status={row.current_status} />,
    },
    {
      id: 'submitted_at',
      label: 'Submitted',
      width: 160,
      render: (row: ApprovalInstance) =>
        row.submitted_at ? new Date(row.submitted_at).toLocaleDateString() : '—',
    },
    { id: 'remarks', label: 'Remarks', minWidth: 200 },
    {
      id: 'actions',
      label: 'Actions',
      width: 200,
      render: (row: ApprovalInstance) =>
        row.current_status === 'pending' ? (
          <Stack direction="row" spacing={0.5}>
            <Button
              size="small"
              variant="outlined"
              color="success"
              startIcon={<CheckCircle />}
              onClick={() => setActionDialog({ instanceId: row.id, decision: 'approved' })}
            >
              Approve
            </Button>
            <Button
              size="small"
              variant="outlined"
              color="error"
              startIcon={<Cancel />}
              onClick={() => setActionDialog({ instanceId: row.id, decision: 'rejected' })}
            >
              Reject
            </Button>
          </Stack>
        ) : (
          <StatusChip status={row.current_status} />
        ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Approval Dashboard"
        subtitle="Review and process pending approvals"
        breadcrumbs={[{ label: 'Workflow' }]}
      />

      <Tabs
        value={statusFilter}
        onChange={(_, v) => setStatusFilter(v)}
        sx={{ mb: 2, borderBottom: '1px solid', borderColor: 'divider' }}
      >
        <Tab label="Pending" value="pending" />
        <Tab label="All" value="all" />
      </Tabs>

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={approvals || []}
          keyExtractor={(row) => row.id}
        />
      )}

      <Dialog open={!!actionDialog} onClose={() => setActionDialog(null)} maxWidth="sm" fullWidth>
        <DialogTitle>
          {actionDialog?.decision === 'approved' ? 'Approve' : actionDialog?.decision === 'rejected' ? 'Reject' : 'Return'} Request
        </DialogTitle>
        <DialogContent>
          <TextField
            fullWidth
            multiline
            rows={3}
            label="Remarks"
            value={remarks}
            onChange={(e) => setRemarks(e.target.value)}
            sx={{ mt: 1 }}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setActionDialog(null)}>Cancel</Button>
          <Button
            variant="contained"
            color={actionDialog?.decision === 'approved' ? 'success' : 'error'}
            onClick={() => {
              if (actionDialog) {
                processMutation.mutate({
                  instanceId: actionDialog.instanceId,
                  decision: actionDialog.decision,
                  remarks,
                });
              }
            }}
            disabled={processMutation.isPending}
          >
            {actionDialog?.decision === 'approved' ? 'Confirm Approval' : 'Confirm Rejection'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default ApprovalDashboardPage;
