import React, { useState, useEffect } from 'react';
import { 
  Box, 
  Grid, 
  Card, 
  CardContent, 
  Typography, 
  Button, 
  Stack, 
  TextField, 
  MenuItem,
  LinearProgress,
  IconButton,
  Tooltip,
  Divider,
  alpha,
  useTheme,
  Collapse,
  Paper,
  FormControl,
  InputLabel,
  Select
} from '@mui/material';
import { 
  CloudUpload as UploadIcon, 
  Description as FileIcon,
  CheckCircle as SuccessIcon,
  Error as ErrorIcon,
  History as HistoryIcon,
  PlayArrow as ProcessIcon,
  DeleteOutline as DeleteIcon,
  ExpandMore as ExpandMoreIcon,
  ExpandLess as ExpandLessIcon,
  Terminal as TerminalIcon,
  BarChart as MetricsIcon,
  CheckCircleOutline as ValidIcon,
  ErrorOutline as InvalidIcon,
  InfoOutlined as InfoIcon
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';

import { ssrApi } from '../../services/ssrApi';
import { useAuthStore } from '../../stores/authStore';
import WorkspaceShell from '../../components/layout/WorkspaceShell';
import StatusChip from '../../components/common/StatusChip';
import { SSRSourceFile, SSRIngestionTask, SSRScheduleType } from '../../types/ssr';

const SCHEDULE_TYPES: { label: string; value: SSRScheduleType }[] = [
  { label: 'SSR (Schedule of Rates)', value: 'ssr' },
  { label: 'CSR (Common Schedule of Rates)', value: 'csr' },
  { label: 'MJP Schedule', value: 'mjp' },
  { label: 'Departmental Rates', value: 'departmental' },
  { label: 'Custom Schedule', value: 'custom' },
];

const SSRUploadPage: React.FC = () => {
  const theme = useTheme();
  const queryClient = useQueryClient();
  const { user } = useAuthStore();
  
  const subdomain = user?.tenant?.subdomain || user?.tenant?.schema_name || 'SUBDOMAIN';
  const expectedPhrase = `PURGE-${subdomain.toUpperCase()}`;
  
  // Form State
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [formData, setFormData] = useState({
    name: '',
    schedule_type: 'ssr' as SSRScheduleType,
    department: 'PWD',
    version_number: '',
    effective_from: '',
    region: 'Maharashtra',
  });

  const [uploading, setUploading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [expandedTask, setExpandedTask] = useState<number | null>(null);

  // Fetch ingestion tasks for monitoring
  const { data: tasks = [], isLoading: tasksLoading } = useQuery({
    queryKey: ['ssr-ingestion-tasks'],
    queryFn: () => ssrApi.getIngestionTasks({ limit: 50 }),
    refetchInterval: (query) => {
      const anyProcessing = query.state.data?.some(t => t.status === 'processing' || t.status === 'pending');
      return anyProcessing ? 3000 : false;
    }
  });

  const stats = {
    totalItems: tasks.reduce((acc, t) => acc + (t.total_items || 0), 0),
    validItems: tasks.reduce((acc, t) => acc + (t.valid_items || 0), 0),
    invalidItems: tasks.reduce((acc, t) => acc + (t.invalid_items || 0), 0),
    successRate: tasks.length > 0 ? (tasks.filter(t => t.status === 'completed').length / tasks.length) * 100 : 0
  };

  const uploadMutation = useMutation({
    mutationFn: (data: FormData) => ssrApi.uploadSourceFile(data, (p) => {
      setUploadProgress(Math.round((p.loaded * 100) / p.total));
    }),
    onSuccess: (data) => {
      toast.success('File uploaded. Initiating A2C reconstruction...');
      setSelectedFile(null);
      setUploading(false);
      setUploadProgress(0);
      processMutation.mutate(data.id);
    },
    onError: (err: any) => {
      toast.error(err.response?.data?.message || 'Upload failed');
      setUploading(false);
    },
  });

  const processMutation = useMutation({
    mutationFn: (id: number) => ssrApi.processSourceFile(id),
    onSuccess: (res) => {
      setExpandedTask(res.task_id); // Auto-expand the monitor for the new task
      queryClient.invalidateQueries({ queryKey: ['ssr-ingestion-tasks'] });
    },
  });

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files?.[0]) {
      const file = e.target.files[0];
      setSelectedFile(file);
      // Auto-fill version name from filename if empty
      if (!formData.name) {
        setFormData(prev => ({ ...prev, name: file.name.split('.')[0].replace(/_/g, ' ') }));
      }
    }
  };

  const handleUpload = () => {
    if (!selectedFile) return;
    if (!formData.version_number || !formData.effective_from) {
      toast.error('Please fill in Version Number and Effective Date');
      return;
    }

    setUploading(true);
    const fd = new FormData();
    fd.append('file_path', selectedFile);
    
    // Append metadata for backend organization
    fd.append('name', formData.name);
    fd.append('schedule_type', formData.schedule_type);
    fd.append('department', formData.department);
    fd.append('version_number', formData.version_number);
    fd.append('effective_from', formData.effective_from);
    fd.append('region', formData.region);
    
    uploadMutation.mutate(fd);
  };

  return (
    <WorkspaceShell
      title="SSR Ingestion Pipeline"
      subtitle="Crucial metadata setup and AI-powered reconstruction monitor"
      actions={
        <Button 
          variant="outlined" 
          color="error" 
          size="small" 
          startIcon={<DeleteIcon />}
          onClick={() => { 
            const promptMessage = `CRITICAL: Purge all SSR data? This cannot be undone.\nTo confirm, type: ${expectedPhrase}`;
            const phrase = window.prompt(promptMessage);
            
            if (phrase) {
              ssrApi.purgeData(phrase, 'subdomain')
                .then((res) => {
                  toast.success(`Successfully deleted ${res.deleted_count} source records.`);
                  queryClient.invalidateQueries();
                })
                .catch((err) => {
                  // Redundant toast removed as apiClient interceptor already handles it.
                  // But we can add a console log for debugging if needed.
                  console.error('Purge failed:', err.response?.data);
                });
            }
          }}
        >
          Purge Pipeline
        </Button>
      }
    >
      <Box sx={{ p: { xs: 2, md: 3 } }}>
        <Grid container spacing={3}>
          {/* Left: Configuration Form */}
          <Grid item xs={12} lg={5}>
            <Card variant="outlined" sx={{ position: 'sticky', top: 24, borderRadius: 2 }}>
              <Box sx={{ p: 2, bgcolor: '#f8fafc', borderBottom: '1px solid', borderColor: 'divider' }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 800, display: 'flex', alignItems: 'center', gap: 1 }}>
                  <InfoIcon fontSize="small" color="primary" /> SSR SOURCE CONFIGURATION
                </Typography>
              </Box>
              <CardContent sx={{ p: 3 }}>
                <Stack spacing={2.5}>
                  <Box
                    sx={{
                      border: '2px dashed',
                      borderColor: selectedFile ? 'primary.main' : 'divider',
                      borderRadius: 2,
                      p: 3,
                      textAlign: 'center',
                      bgcolor: selectedFile ? alpha(theme.palette.primary.main, 0.02) : '#fbfcfd',
                      cursor: 'pointer',
                      '&:hover': { borderColor: 'primary.main', bgcolor: alpha(theme.palette.primary.main, 0.05) }
                    }}
                    onClick={() => document.getElementById('ssr-file-input')?.click()}
                  >
                    <input type="file" id="ssr-file-input" hidden onChange={handleFileSelect} accept=".pdf,.xlsx,.xls" />
                    <UploadIcon sx={{ fontSize: 32, color: selectedFile ? 'primary.main' : 'text.disabled', mb: 1 }} />
                    <Typography variant="body2" sx={{ fontWeight: 800 }}>
                      {selectedFile ? selectedFile.name : 'Select SSR PDF or Excel'}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">
                      {selectedFile ? `${(selectedFile.size / 1024).toFixed(1)} KB` : 'Supports government standard formats'}
                    </Typography>
                  </Box>

                  <TextField
                    label="Version Name"
                    fullWidth
                    value={formData.name}
                    onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                    placeholder="e.g. PWD Garden SSR 2023"
                  />

                  <Grid container spacing={2}>
                    <Grid item xs={6}>
                      <FormControl fullWidth>
                        <InputLabel>Schedule Type</InputLabel>
                        <Select
                          label="Schedule Type"
                          value={formData.schedule_type}
                          onChange={(e) => setFormData({ ...formData, schedule_type: e.target.value as SSRScheduleType })}
                        >
                          {SCHEDULE_TYPES.map(t => <MenuItem key={t.value} value={t.value}>{t.label}</MenuItem>)}
                        </Select>
                      </FormControl>
                    </Grid>
                    <Grid item xs={6}>
                      <TextField
                        label="Department"
                        fullWidth
                        value={formData.department}
                        onChange={(e) => setFormData({ ...formData, department: e.target.value })}
                      />
                    </Grid>
                  </Grid>

                  <Grid container spacing={2}>
                    <Grid item xs={6}>
                      <TextField
                        label="Version Number"
                        fullWidth
                        required
                        value={formData.version_number}
                        onChange={(e) => setFormData({ ...formData, version_number: e.target.value })}
                        placeholder="e.g. 2023-24"
                      />
                    </Grid>
                    <Grid item xs={6}>
                      <TextField
                        label="Effective From"
                        type="date"
                        fullWidth
                        required
                        InputLabelProps={{ shrink: true }}
                        value={formData.effective_from}
                        onChange={(e) => setFormData({ ...formData, effective_from: e.target.value })}
                      />
                    </Grid>
                  </Grid>

                  <TextField
                    label="Region / Jurisdiction"
                    fullWidth
                    value={formData.region}
                    onChange={(e) => setFormData({ ...formData, region: e.target.value })}
                    placeholder="e.g. Mumbai / All India"
                  />

                  {uploading && (
                    <Box sx={{ width: '100%' }}>
                      <Stack direction="row" justifyContent="space-between" sx={{ mb: 1 }}>
                        <Typography variant="caption" sx={{ fontWeight: 800 }}>Uploading Source...</Typography>
                        <Typography variant="caption" sx={{ fontWeight: 800 }}>{uploadProgress}%</Typography>
                      </Stack>
                      <LinearProgress variant="determinate" value={uploadProgress} sx={{ height: 6, borderRadius: 3 }} />
                    </Box>
                  )}

                  <Button
                    variant="contained"
                    fullWidth
                    size="large"
                    disabled={!selectedFile || uploading}
                    onClick={handleUpload}
                    startIcon={<ProcessIcon />}
                  >
                    Start Processing
                  </Button>
                </Stack>
              </CardContent>
            </Card>
          </Grid>

          {/* Right: Pipeline Dashboard */}
          <Grid item xs={12} lg={7}>
            <Stack spacing={3}>
              {/* Metrics Summary */}
              <Grid container spacing={2}>
                {[
                  { label: 'Ingested Items', value: stats.totalItems, icon: <MetricsIcon />, color: 'primary' },
                  { label: 'Successful', value: stats.validItems, icon: <ValidIcon />, color: 'success' },
                  { label: 'Flagged', value: stats.invalidItems, icon: <InvalidIcon />, color: 'error' },
                ].map((stat, i) => (
                  <Grid item xs={4} key={i}>
                    <Paper variant="outlined" sx={{ p: 2, textAlign: 'center', borderRadius: 2 }}>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, fontSize: '10px', textTransform: 'uppercase' }}>{stat.label}</Typography>
                      <Typography variant="h6" sx={{ fontWeight: 900 }}>{stat.value}</Typography>
                    </Paper>
                  </Grid>
                ))}
              </Grid>

              <Card variant="outlined">
                <Box sx={{ p: 2, bgcolor: '#0f172a', color: 'white', display: 'flex', alignItems: 'center', gap: 1.5, borderRadius: '8px 8px 0 0' }}>
                  <TerminalIcon fontSize="small" sx={{ color: '#10b981' }} />
                  <Typography variant="subtitle2" sx={{ fontWeight: 900, fontSize: '12px', letterSpacing: '0.05em' }}>
                    SSR INGESTION MONITOR v2.0
                  </Typography>
                </Box>
                <CardContent sx={{ p: 0 }}>
                  <Box sx={{ maxHeight: 600, overflowY: 'auto' }}>
                    {tasks.map((task) => (
                      <Box 
                        key={task.id} 
                        sx={{ 
                          borderBottom: '1px solid #f1f5f9',
                          bgcolor: expandedTask === task.id ? alpha(theme.palette.primary.main, 0.02) : 'transparent'
                        }}
                      >
                        <Box 
                          sx={{ 
                            p: 2, 
                            display: 'flex', 
                            alignItems: 'center', 
                            justifyContent: 'space-between',
                            cursor: 'pointer'
                          }}
                          onClick={() => setExpandedTask(expandedTask === task.id ? null : task.id)}
                        >
                          <Stack direction="row" spacing={2} alignItems="center">
                            <FileIcon sx={{ fontSize: 20, color: task.task_type === 'pdf' ? 'error.main' : 'success.main' }} />
                            <Box>
                              <Typography variant="body2" sx={{ fontWeight: 800 }}>{task.file_name}</Typography>
                              <Typography variant="caption" color="text.secondary">
                                {task.task_type.toUpperCase()} • {new Date(task.created_at).toLocaleString()}
                              </Typography>
                            </Box>
                          </Stack>
                          <Stack direction="row" spacing={2} alignItems="center">
                            <StatusChip status={task.status} size="small" />
                            {expandedTask === task.id ? <ExpandLessIcon fontSize="small" /> : <ExpandMoreIcon fontSize="small" />}
                          </Stack>
                        </Box>
                        
                        <Collapse in={expandedTask === task.id}>
                          <Box sx={{ px: 2, pb: 2 }}>
                            {/* In-place progress for active tasks */}
                            {(task.status === 'processing' || task.status === 'pending') && (
                              <Box sx={{ mb: 2, p: 2, bgcolor: alpha(theme.palette.primary.main, 0.05), borderRadius: 1.5 }}>
                                <Stack direction="row" justifyContent="space-between" sx={{ mb: 1 }}>
                                  <Typography variant="caption" sx={{ fontWeight: 800, color: 'primary.main' }}>RECONSTRUCTING LAYOUT...</Typography>
                                  <Typography variant="caption" sx={{ fontWeight: 800 }}>{task.processed_items} items</Typography>
                                </Stack>
                                <LinearProgress variant="indeterminate" sx={{ height: 4, borderRadius: 2 }} />
                              </Box>
                            )}

                            {/* Terminal Logs */}
                            <Box sx={{ bgcolor: '#0f172a', p: 2, borderRadius: 1.5, maxHeight: 300, overflowY: 'auto' }}>
                              <Box sx={{ fontFamily: 'JetBrains Mono, monospace', fontSize: '11px', color: '#94a3b8' }}>
                                {(task.logs || []).map((log, i) => (
                                  <Box key={i} sx={{ mb: 0.5, display: 'flex', gap: 1.5 }}>
                                    <Typography variant="inherit" sx={{ color: 'rgba(255,255,255,0.2)', minWidth: 100 }}>
                                      [{new Date(log.timestamp).toLocaleTimeString()}]
                                    </Typography>
                                    <Typography 
                                      variant="inherit" 
                                      sx={{ 
                                        color: log.level === 'SUCCESS' ? '#10b981' : log.level === 'ERROR' ? '#f43f5e' : log.level === 'WARNING' ? '#f59e0b' : '#cbd5e1',
                                        fontWeight: log.level === 'SUCCESS' ? 700 : 400
                                      }}
                                    >
                                      {log.level}: {log.message}
                                    </Typography>
                                  </Box>
                                ))}
                                {(!task.logs || task.logs.length === 0) && (
                                  <Typography variant="inherit" sx={{ opacity: 0.4, fontStyle: 'italic' }}>Initializing execution engine...</Typography>
                                )}
                              </Box>
                            </Box>

                            {/* Metadata Summary */}
                            <Box sx={{ mt: 2, display: 'flex', gap: 3 }}>
                              <Box>
                                <Typography variant="caption" color="text.secondary" display="block">DEPARTMENT</Typography>
                                <Typography variant="caption" sx={{ fontWeight: 800 }}>
                                  {`${task.result_summary?.department || 'N/A'}`}
                                </Typography>
                              </Box>
                              <Box>
                                <Typography variant="caption" color="text.secondary" display="block">VERSION</Typography>
                                <Typography variant="caption" sx={{ fontWeight: 800 }}>
                                  {`${task.result_summary?.version_number || 'N/A'}`}
                                </Typography>
                              </Box>
                              <Box>
                                <Typography variant="caption" color="text.secondary" display="block">REGION</Typography>
                                <Typography variant="caption" sx={{ fontWeight: 800 }}>
                                  {`${task.result_summary?.region || 'N/A'}`}
                                </Typography>
                              </Box>
                            </Box>
                          </Box>
                        </Collapse>
                      </Box>
                    ))}
                    {tasks.length === 0 && !tasksLoading && (
                      <Box sx={{ p: 8, textAlign: 'center' }}>
                        <Typography variant="body2" color="text.secondary">No pipeline activity detected.</Typography>
                      </Box>
                    )}
                  </Box>
                </CardContent>
              </Card>
            </Stack>
          </Grid>
        </Grid>
      </Box>
    </WorkspaceShell>
  );
};

export default SSRUploadPage;
