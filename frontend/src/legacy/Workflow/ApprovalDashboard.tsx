import React, { useState, useEffect } from 'react';
import {
  Box,
  Paper,
  Typography,
  Tabs,
  Tab,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Chip,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Alert
} from '@mui/material';
import {
  Check as ApproveIcon,
  Close as RejectIcon,
  Visibility as ViewIcon
} from '@mui/icons-material';
import { workflowApi } from '../../services/workflowApi';

interface ApprovalItem {
  id: number;
  workflow_name: string;
  content_type_name: string;
  object_id: number;
  current_status: string;
  submitted_at: string;
  remarks: string;
}

const ApprovalDashboard: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [approvals, setApprovals] = useState<ApprovalItem[]>([]);
  const [selectedApproval, setSelectedApproval] = useState<ApprovalItem | null>(null);
  const [decisionDialogOpen, setDecisionDialogOpen] = useState(false);
  const [decision, setDecision] = useState<'approved' | 'rejected' | 'return'>('approved');
  const [remarks, setRemarks] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadApprovals();
  }, [activeTab]);

  const loadApprovals = async () => {
    try {
      const status = activeTab === 0 ? 'pending' : 'all';
      const response = await workflowApi.getMyApprovals(status);
      setApprovals(response.data || []);
    } catch (err: any) {
      setError('Failed to load approvals');
    }
  };

  const handleDecision = (approval: ApprovalItem, d: 'approved' | 'rejected' | 'return') => {
    setSelectedApproval(approval);
    setDecision(d);
    setRemarks('');
    setDecisionDialogOpen(true);
  };

  const submitDecision = async () => {
    if (!selectedApproval) return;
    try {
      setLoading(true);
      await workflowApi.processApproval(selectedApproval.id, decision, remarks);
      setDecisionDialogOpen(false);
      setSelectedApproval(null);
      loadApprovals();
    } catch (err: any) {
      setError('Failed to process decision');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" gutterBottom>Approval Dashboard</Typography>
      <Paper sx={{ mb: 3 }}>
        <Tabs value={activeTab} onChange={(_, v) => setActiveTab(v)}>
          <Tab label="Pending" />
          <Tab label="History" />
        </Tabs>
      </Paper>
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Workflow</TableCell>
              <TableCell>Object</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Submitted</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {approvals.map((item) => (
              <TableRow key={item.id}>
                <TableCell>{item.workflow_name}</TableCell>
                <TableCell>{item.content_type_name} #{item.object_id}</TableCell>
                <TableCell><Chip label={item.current_status} color={item.current_status === 'pending' ? 'warning' : 'success'} size="small" /></TableCell>
                <TableCell>{new Date(item.submitted_at).toLocaleDateString()}</TableCell>
                <TableCell>
                  {item.current_status === 'pending' && (
                    <Box sx={{ display: 'flex', gap: 1 }}>
                      <Button size="small" color="success" onClick={() => handleDecision(item, 'approved')}><ApproveIcon /></Button>
                      <Button size="small" color="error" onClick={() => handleDecision(item, 'rejected')}><RejectIcon /></Button>
                    </Box>
                  )}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Dialog open={decisionDialogOpen} onClose={() => setDecisionDialogOpen(false)}>
        <DialogTitle>Process Approval</DialogTitle>
        <DialogContent>
          <Typography sx={{ mt: 1 }}>Decision: {decision}</Typography>
          <TextField fullWidth multiline rows={3} label="Remarks" value={remarks} onChange={(e) => setRemarks(e.target.value)} sx={{ mt: 2 }} />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setDecisionDialogOpen(false)}>Cancel</Button>
          <Button variant="contained" onClick={submitDecision} disabled={loading}>Confirm</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default ApprovalDashboard;
