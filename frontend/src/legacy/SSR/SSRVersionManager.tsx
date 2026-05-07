import React, { useState, useEffect } from 'react';
import {
  Box, Paper, Typography, Button, Dialog, DialogTitle, DialogContent,
  DialogActions, TextField, FormControl, InputLabel, Select, MenuItem,
  Alert, Chip, Grid
} from '@mui/material';
import { Add as AddIcon, History as HistoryIcon } from '@mui/icons-material';
import { ssrApi } from '../../services/ssrApi';

interface SSRVersionManagerProps {
  open: boolean;
  onClose: () => void;
  onVersionCreated: () => void;
}

const SSRVersionManager: React.FC<SSRVersionManagerProps> = ({ open, onClose, onVersionCreated }) => {
  const [sourceVersion, setSourceVersion] = useState('');
  const [newVersionName, setNewVersionName] = useState('');
  const [newVersionNumber, setNewVersionNumber] = useState('');
  const [effectiveFrom, setEffectiveFrom] = useState('');
  const [department, setDepartment] = useState('');
  const [scheduleType, setScheduleType] = useState('ssr');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [availableVersions, setAvailableVersions] = useState<any[]>([]);

  useEffect(() => { if (open) loadVersions(); }, [open]);

  const loadVersions = async () => {
    try {
      const res = await ssrApi.getAvailableVersions();
      setAvailableVersions(res.data.data);
    } catch (e) { setError('Failed to load versions'); }
  };

  const handleCreate = async () => {
    if (!sourceVersion || !newVersionName || !newVersionNumber || !effectiveFrom) {
      setError('Required fields missing');
      return;
    }
    setLoading(true);
    try {
      const versionCode = `${scheduleType}_${newVersionNumber}_${department}`.toLowerCase().replace(/\s+/g, '_');
      await ssrApi.createVersionRevision(Number(sourceVersion), {
        name: newVersionName, version_number: newVersionNumber, version_code: versionCode,
        effective_from: effectiveFrom, department, schedule_type: scheduleType
      });
      onVersionCreated();
      onClose();
    } catch (e: any) { setError(e.response?.data?.error || 'Failed'); }
    finally { setLoading(false); }
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle><HistoryIcon sx={{ mr: 1, verticalAlign: 'middle' }} /> New SSR Version</DialogTitle>
      <DialogContent sx={{ pt: 2 }}>
        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
        <Grid container spacing={2}>
          <Grid item xs={12}><FormControl fullWidth><InputLabel>Source</InputLabel><Select value={sourceVersion} onChange={e => setSourceVersion(e.target.value)} label="Source">{availableVersions.map(v => <MenuItem key={v.id} value={v.id}>{v.name} ({v.version_number})</MenuItem>)}</Select></FormControl></Grid>
          <Grid item xs={6}><TextField fullWidth label="Name" value={newVersionName} onChange={e => setNewVersionName(e.target.value)} /></Grid>
          <Grid item xs={6}><TextField fullWidth label="Number" value={newVersionNumber} onChange={e => setNewVersionNumber(e.target.value)} /></Grid>
          <Grid item xs={6}><TextField fullWidth type="date" label="From" value={effectiveFrom} onChange={e => setEffectiveFrom(e.target.value)} InputLabelProps={{ shrink: true }} /></Grid>
          <Grid item xs={6}><TextField fullWidth label="Dept" value={department} onChange={e => setDepartment(e.target.value)} /></Grid>
        </Grid>
      </DialogContent>
      <DialogActions><Button onClick={onClose}>Cancel</Button><Button onClick={handleCreate} variant="contained" disabled={loading} startIcon={<AddIcon />}>Create</Button></DialogActions>
    </Dialog>
  );
};

export default SSRVersionManager;
