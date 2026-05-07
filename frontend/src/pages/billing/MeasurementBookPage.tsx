import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Stack,
  Alert,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
} from '@mui/material';
import { Delete as DeleteIcon } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingApi } from '../../services/billingApi';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { MeasurementBook, WorkOrder } from '../../types/billing';

interface MBItemEntry {
  work_order_item_id: number;
  current_quantity: number;
  location: string;
  item_number: string;
  description: string;
  unit: string;
  estimated_quantity: number;
  previous_billed: number;
}

const MeasurementBookPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedWorkOrderId, setSelectedWorkOrderId] = useState<number | null>(null);
  const [mbItems, setMbItems] = useState<MBItemEntry[]>([]);
  const [showCreateForm, setShowCreateForm] = useState(false);

  const { data: workOrders } = useQuery({
    queryKey: ['work-orders'],
    queryFn: () => tenderApi.getWorkOrders({ limit: 50 }),
  });

  const { data: measurementBooks, isLoading } = useQuery({
    queryKey: ['measurement-books'],
    queryFn: () => billingApi.getMeasurementBooks({ limit: 50 }),
  });

  const createMBMutation = useMutation({
    mutationFn: () => {
      if (!selectedWorkOrderId) throw new Error('Select a work order');
      return billingApi.createMeasurementBook(selectedWorkOrderId, {
        period_from: new Date().toISOString().split('T')[0],
        period_to: new Date().toISOString().split('T')[0],
        items: mbItems.map((item) => ({
          work_order_item_id: item.work_order_item_id,
          current_quantity: item.current_quantity,
          location: item.location,
        })),
      });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['measurement-books'] });
      setShowCreateForm(false);
      setMbItems([]);
    },
  });

  const mbColumns = [
    { id: 'mb_number', label: 'MB #', width: 140 },
    { id: 'work_order', label: 'Work Order', width: 120 },
    {
      id: 'total_amount',
      label: 'Amount',
      align: 'right' as const,
      width: 130,
      render: (row: MeasurementBook) => `₹${(row.total_amount || 0).toLocaleString()}`,
    },
    {
      id: 'status',
      label: 'Status',
      width: 110,
      render: (row: MeasurementBook) => <StatusChip status={row.status} />,
    },
    {
      id: 'mb_date',
      label: 'Date',
      width: 120,
      render: (row: MeasurementBook) =>
        row.mb_date ? new Date(row.mb_date).toLocaleDateString() : '—',
    },
  ];

  const handleQuantityChange = (index: number, value: number) => {
    setMbItems((prev) =>
      prev.map((item, i) => {
        if (i !== index) return item;
        return {
          ...item,
          current_quantity: value,
        };
      })
    );
  };

  return (
    <Box>
      <PageHeader
        title="Measurement Books"
        subtitle="Create and manage measurement books for work orders"
        breadcrumbs={[{ label: 'Billing' }, { label: 'Measurement Books' }]}
        actions={
          <Button variant="contained" onClick={() => setShowCreateForm(true)}>
            Create MB
          </Button>
        }
      />

      {showCreateForm && (
        <Card variant="outlined" sx={{ mb: 3 }}>
          <CardContent>
            <Typography variant="subtitle2" gutterBottom>Create Measurement Book</Typography>

            <FormControl size="small" fullWidth sx={{ mb: 2, mt: 1 }}>
              <InputLabel>Select Work Order</InputLabel>
              <Select
                value={selectedWorkOrderId ?? ''}
                label="Select Work Order"
                onChange={(e) => setSelectedWorkOrderId(Number(e.target.value))}
              >
                {(workOrders || []).map((wo: WorkOrder) => (
                  <MenuItem key={wo.id} value={wo.id}>
                    {wo.work_order_number} — ₹{(wo.work_order_amount || 0).toLocaleString()}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>

            {mbItems.length > 0 && (
              <TableContainer component={Paper} variant="outlined" sx={{ mb: 2 }}>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>Item</TableCell>
                      <TableCell>Unit</TableCell>
                      <TableCell align="right">Est. Qty</TableCell>
                      <TableCell align="right">Prev. Billed</TableCell>
                      <TableCell align="right">Current Qty</TableCell>
                      <TableCell align="right">Cumulative</TableCell>
                      <TableCell width={40} />
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {mbItems.map((item, idx) => {
                      const cumulative = item.previous_billed + item.current_quantity;
                      const isOverbilling = cumulative > item.estimated_quantity;
                      return (
                        <TableRow key={idx} sx={{ bgcolor: isOverbilling ? '#fff8e1' : undefined }}>
                          <TableCell>{item.description}</TableCell>
                          <TableCell>{item.unit}</TableCell>
                          <TableCell align="right">{item.estimated_quantity}</TableCell>
                          <TableCell align="right">{item.previous_billed}</TableCell>
                          <TableCell>
                            <TextField
                              size="small"
                              type="number"
                              variant="standard"
                              value={item.current_quantity}
                              onChange={(e) => handleQuantityChange(idx, Number(e.target.value))}
                              sx={{ width: 80 }}
                              inputProps={{ style: { textAlign: 'right' }, min: 0.001, step: 0.001 }}
                              error={isOverbilling}
                            />
                          </TableCell>
                          <TableCell align="right">
                            <Typography
                              variant="body2"
                              color={isOverbilling ? 'error' : 'text.primary'}
                              fontWeight={isOverbilling ? 600 : 400}
                            >
                              {cumulative.toFixed(3)}
                            </Typography>
                          </TableCell>
                          <TableCell>
                            <IconButton size="small" onClick={() => setMbItems((prev) => prev.filter((_, i) => i !== idx))}>
                              <DeleteIcon fontSize="small" />
                            </IconButton>
                          </TableCell>
                        </TableRow>
                      );
                    })}
                  </TableBody>
                </Table>
              </TableContainer>
            )}

            {mbItems.some((item) => item.previous_billed + item.current_quantity > item.estimated_quantity) && (
              <Alert severity="error" sx={{ mb: 2 }}>
                Over-billing detected! Cumulative quantity exceeds estimated quantity for one or more items.
              </Alert>
            )}

            <Stack direction="row" spacing={1}>
              <Button
                variant="contained"
                onClick={() => createMBMutation.mutate()}
                disabled={
                  !selectedWorkOrderId ||
                  mbItems.length === 0 ||
                  mbItems.some((item) => item.current_quantity <= 0) ||
                  createMBMutation.isPending
                }
              >
                {createMBMutation.isPending ? 'Creating...' : 'Create Measurement Book'}
              </Button>
              <Button variant="outlined" onClick={() => setShowCreateForm(false)}>
                Cancel
              </Button>
            </Stack>
          </CardContent>
        </Card>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={mbColumns}
          data={measurementBooks || []}
          keyExtractor={(row) => row.id}
        />
      )}
    </Box>
  );
};

export default MeasurementBookPage;
