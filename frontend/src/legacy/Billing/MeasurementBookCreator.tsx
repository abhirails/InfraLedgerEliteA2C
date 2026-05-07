import React, { useState, useEffect } from 'react';
import {
  Box, Paper, Typography, Grid, TextField, Button, Table, TableBody,
  TableCell, TableContainer, TableHead, TableRow, Alert, MenuItem,
  Select, FormControl, InputLabel, CircularProgress
} from '@mui/material';
import { Save as SaveIcon } from '@mui/icons-material';
import { billingApi } from '../../services/billingApi';

interface WorkOrderOption {
  id: number;
  work_order_number: string;
  contractor_name: string;
  work_order_amount: number;
  status: string;
}

interface MeasurementItem {
  work_order_item_id: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  previous_quantity: number;
  current_quantity: number;
  cumulative_quantity: number;
  amount: number;
  location: string;
}

const MeasurementBookCreator: React.FC = () => {
  const [workOrders, setWorkOrders] = useState<WorkOrderOption[]>([]);
  const [selectedWorkOrderId, setSelectedWorkOrderId] = useState<number | ''>('');
  const [items, setItems] = useState<MeasurementItem[]>([]);
  const [periodFrom, setPeriodFrom] = useState('');
  const [periodTo, setPeriodTo] = useState('');
  const [loading, setLoading] = useState(false);
  const [loadingWorkOrders, setLoadingWorkOrders] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadWorkOrders = async () => {
      try {
        setLoadingWorkOrders(true);
        const res = await billingApi.listWorkOrders();
        setWorkOrders(res.data || res.results || []);
      } catch (e) {
        setError('Failed to load work orders');
      } finally {
        setLoadingWorkOrders(false);
      }
    };
    loadWorkOrders();
  }, []);

  const handleWorkOrderSelect = async (workOrderId: number) => {
    setSelectedWorkOrderId(workOrderId);
    setItems([]);
    setError(null);

    try {
      const res = await billingApi.getWorkOrderDetails(workOrderId);
      setItems(
        (res.data.items || []).map((it: any) => ({
          work_order_item_id: it.id,
          item_number: it.item_number,
          description: it.description,
          unit: it.unit,
          rate: parseFloat(it.estimated_rate || it.rate || 0),
          previous_quantity: parseFloat(it.previous_quantity || 0),
          current_quantity: 0,
          cumulative_quantity: parseFloat(it.previous_quantity || 0),
          amount: 0,
          location: '',
        }))
      );
    } catch (e) {
      setError('Failed to load work order details');
    }
  };

  const updateQty = (idx: number, qty: number) => {
    const newItems = [...items];
    newItems[idx] = {
      ...newItems[idx],
      current_quantity: qty,
      amount: qty * newItems[idx].rate,
      cumulative_quantity: newItems[idx].previous_quantity + qty,
    };
    setItems(newItems);
  };

  const handleSave = async () => {
    if (!selectedWorkOrderId) {
      setError('Please select a work order first');
      return;
    }
    try {
      setLoading(true);
      setError(null);
      await billingApi.createMeasurementBook({
        work_order_id: selectedWorkOrderId,
        period_from: periodFrom,
        period_to: periodTo,
        items,
      });
      alert('MB Created successfully!');
    } catch (e: any) {
      const msg =
        e.response?.data?.error ||
        e.response?.data?.detail ||
        'Failed to create MB';
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" gutterBottom>
        Measurement Book Entry
      </Typography>
      {error && <Alert severity="error">{error}</Alert>}

      <Paper sx={{ p: 2, mb: 2 }}>
        <Grid container spacing={2}>
          <Grid item xs={12}>
            <FormControl fullWidth>
              <InputLabel>Work Order</InputLabel>
              {loadingWorkOrders ? (
                <CircularProgress size={24} />
              ) : (
                <Select
                  value={selectedWorkOrderId}
                  onChange={(e) =>
                    handleWorkOrderSelect(e.target.value as number)
                  }
                  label="Work Order"
                >
                  <MenuItem value="">
                    <em>Select a Work Order</em>
                  </MenuItem>
                  {workOrders.map((wo) => (
                    <MenuItem key={wo.id} value={wo.id}>
                      {wo.work_order_number} — {wo.contractor_name} (
                      {wo.status})
                    </MenuItem>
                  ))}
                </Select>
              )}
            </FormControl>
          </Grid>
          <Grid item xs={6}>
            <TextField
              label="Period From"
              type="date"
              fullWidth
              InputLabelProps={{ shrink: true }}
              value={periodFrom}
              onChange={(e) => setPeriodFrom(e.target.value)}
            />
          </Grid>
          <Grid item xs={6}>
            <TextField
              label="Period To"
              type="date"
              fullWidth
              InputLabelProps={{ shrink: true }}
              value={periodTo}
              onChange={(e) => setPeriodTo(e.target.value)}
            />
          </Grid>
        </Grid>
      </Paper>

      {items.length > 0 && (
        <>
          <TableContainer component={Paper}>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>Item</TableCell>
                  <TableCell>Unit</TableCell>
                  <TableCell>Rate</TableCell>
                  <TableCell>Prev Qty</TableCell>
                  <TableCell>Current Qty</TableCell>
                  <TableCell>Cumulative</TableCell>
                  <TableCell>Amount</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {items.map((it, idx) => (
                  <TableRow key={it.work_order_item_id}>
                    <TableCell>
                      {it.item_number}: {it.description}
                    </TableCell>
                    <TableCell>{it.unit}</TableCell>
                    <TableCell>{it.rate.toFixed(2)}</TableCell>
                    <TableCell>{it.previous_quantity.toFixed(3)}</TableCell>
                    <TableCell>
                      <TextField
                        type="number"
                        size="small"
                        inputProps={{ min: 0, step: 0.001 }}
                        value={it.current_quantity || ''}
                        onChange={(e) =>
                          updateQty(idx, parseFloat(e.target.value) || 0)
                        }
                      />
                    </TableCell>
                    <TableCell>{it.cumulative_quantity.toFixed(3)}</TableCell>
                    <TableCell>{it.amount.toFixed(2)}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
          <Box sx={{ mt: 2, display: 'flex', justifyContent: 'flex-end' }}>
            <Button
              variant="contained"
              startIcon={<SaveIcon />}
              onClick={handleSave}
              disabled={loading || !periodFrom || !periodTo}
            >
              {loading ? 'Saving...' : 'Save MB'}
            </Button>
          </Box>
        </>
      )}
    </Box>
  );
};

export default MeasurementBookCreator;
