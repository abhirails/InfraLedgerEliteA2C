import React, { useState } from 'react';
import {
  Box, Paper, Typography, Button, Divider, List, ListItem, ListItemText,
  Chip, Alert, CircularProgress, Dialog, DialogTitle, DialogContent, DialogActions
} from '@mui/material';
import {
  CheckCircle as CheckCircleIcon,
  Error as ErrorIcon,
  History as HistoryIcon,
  Shield as ShieldIcon,
  Assessment as AssessmentIcon
} from '@mui/icons-material';
import { ssrApi } from '../../services/ssrApi';
import { SSRVersion } from '../../types/ssr';

interface SSRVersionDetailsProps {
  version: SSRVersion;
  onUpdate: () => void;
}

const SSRVersionDetails: React.FC<SSRVersionDetailsProps> = ({ version, onUpdate }) => {
  const [loading, setLoading] = useState(false);
  const [impactData, setImpactData] = useState<any>(null);
  const [showImpact, setShowImpact] = useState(false);
  const [integrityStatus, setIntegrityStatus] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleActivate = async () => {
    setLoading(true);
    try {
      const res = await ssrApi.activateVersion(version.id);
      setImpactData(res.data.impact);
      setShowImpact(true);
      onUpdate();
    } catch (e: any) {
      setError(e.response?.data?.error || 'Failed to activate version');
    } finally {
      setLoading(false);
    }
  };

  const handleVerifyIntegrity = async () => {
    setLoading(true);
    try {
      const res = await ssrApi.verifyVersionIntegrity(version.id);
      setIntegrityStatus(res.data);
    } catch (e: any) {
      setError('Integrity check failed');
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'active': return 'success';
      case 'archived': return 'warning';
      case 'draft': return 'default';
      default: return 'error';
    }
  };

  return (
    <Box sx={{ mt: 3 }}>
      <Paper sx={{ p: 3, borderLeft: 6, borderColor: 'primary.main' }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
          <Box>
            <Typography variant="h5" gutterBottom>
              {version.name}
              <Chip 
                label={version.status_display} 
                color={getStatusColor(version.status) as any}
                size="small"
                sx={{ ml: 2 }}
              />
            </Typography>
            <Typography color="textSecondary">
              Version: {version.version_number} | Department: {version.department}
            </Typography>
          </Box>
          <Box>
            {version.status === 'draft' && (
              <Button 
                variant="contained" 
                startIcon={<CheckCircleIcon />}
                onClick={handleActivate}
                disabled={loading}
              >
                Activate Version
              </Button>
            )}
            {version.status === 'active' && (
              <Button 
                variant="outlined" 
                startIcon={<ShieldIcon />}
                onClick={handleVerifyIntegrity}
                disabled={loading}
                sx={{ ml: 1 }}
              >
                Verify Integrity
              </Button>
            )}
          </Box>
        </Box>

        <Divider sx={{ my: 2 }} />

        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

        {integrityStatus && (
          <Alert 
            severity={integrityStatus.is_valid ? "success" : "error"} 
            sx={{ mb: 2 }}
            icon={integrityStatus.is_valid ? <CheckCircleIcon /> : <ErrorIcon />}
          >
            {integrityStatus.message}
            <Typography variant="caption" display="block">
              Checksum: {integrityStatus.checksum}
            </Typography>
          </Alert>
        )}

        <Box sx={{ display: 'flex', gap: 4 }}>
          <Box>
            <Typography variant="subtitle2" color="textSecondary">Effective From</Typography>
            <Typography>{new Date(version.effective_from).toLocaleDateString()}</Typography>
          </Box>
          <Box>
            <Typography variant="subtitle2" color="textSecondary">Total Items</Typography>
            <Typography>{version.total_items}</Typography>
          </Box>
          <Box>
            <Typography variant="subtitle2" color="textSecondary">UUID</Typography>
            <Typography variant="caption">{version.uuid}</Typography>
          </Box>
        </Box>
      </Paper>

      {/* Impact Analysis Dialog */}
      <Dialog open={showImpact} onClose={() => setShowImpact(false)} maxWidth="sm" fullWidth>
        <DialogTitle>
          <AssessmentIcon sx={{ mr: 1, verticalAlign: 'middle' }} /> 
          Activation Impact Analysis
        </DialogTitle>
        <DialogContent>
          {impactData && (
            <Box>
              <Alert severity="info" sx={{ mb: 2 }}>
                Version activated successfully. Analysis of affected estimates below.
              </Alert>
              <List>
                <ListItem>
                  <ListItemText 
                    primary="Affected Estimates" 
                    secondary={`${impactData.affected_estimates} estimates are linked to the previous version.`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemText 
                    primary="Average Rate Change" 
                    secondary={`${impactData.rate_changes.average_change_percentage?.toFixed(2)}%`} 
                  />
                </ListItem>
                {impactData.recommendations.map((rec: string, i: number) => (
                  <ListItem key={i}>
                    <ListItemText primary="Recommendation" secondary={rec} />
                  </ListItem>
                ))}
              </List>
            </Box>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setShowImpact(false)}>Close</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default SSRVersionDetails;
