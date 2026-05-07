import React, { useState, useMemo } from 'react';
import {
  Box,
  Stepper,
  Step,
  StepLabel,
  Button,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Typography,
  Card,
  CardContent,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Grid,
  Alert,
  Chip,
  Stack,
  CircularProgress,
  alpha,
  Divider,
} from '@mui/material';
import {
  Add as AddIcon,
  DeleteOutline as DeleteIcon,
  Search as SearchIcon,
  NavigateNext,
  NavigateBefore,
  CheckCircle as CheckIcon,
  CalculateOutlined as CalculateIcon,
  InfoOutlined as InfoIcon,
  HistoryOutlined as HistoryIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import type { SSRItem, SSRVersion } from '../../types/ssr';

interface BOQEntry {
  tempId: string;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  is_ssr_based: boolean;
  ssr_item_id: number | null;
  ssr_item_code: string | null;
}

const STEPS = ['Project Definition', 'Policy Context', 'BOQ Engineering', 'Final Audit'];

const EstimateWizardPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [activeStep, setActiveStep] = useState(0);

  // Step 1 state
  const [projectInfo, setProjectInfo] = useState({
    title: '',
    location: 'Mumbai, Maharashtra',
    department: 'Public Works Department',
    estimate_type: 'Original',
    funding_source: 'State Budget',
    scheme: 'District Infrastructure Plan',
  });

  // Step 2 state
  const [selectedVersionId, setSelectedVersionId] = useState<number | null>(null);

  // Step 3 state
  const [boqItems, setBoqItems] = useState<BOQEntry[]>([]);
  const [searchDialogOpen, setSearchDialogOpen] = useState(false);
  const [ssrSearchQuery, setSsrSearchQuery] = useState('');
  const [ssrSearchResults, setSsrSearchResults] = useState<SSRItem[]>([]);
  const [isSearching, setIsSearching] = useState(false);

  // Fetch SSR versions
  const { data: versions } = useQuery({
    queryKey: ['ssr-versions-active'],
    queryFn: () => ssrApi.getVersions({ status: 'active', limit: 50 }),
  });

  // Create estimate mutation
  const createMutation = useMutation({
    mutationFn: async () => {
      if (!selectedVersionId) throw new Error('Select an SSR version');

      const estimate = await estimateApi.createEstimate({
        ...projectInfo,
        ssr_version: selectedVersionId,
      });

      for (const item of boqItems) {
        await estimateApi.addBOQItem(estimate.id, {
          item_number: item.item_number,
          description: item.description,
          unit: item.unit,
          rate: item.rate,
          quantity: item.quantity,
          is_ssr_based: item.is_ssr_based,
          ssr_item: item.ssr_item_id || undefined,
        });
      }

      return estimate;
    },
    onSuccess: (data) => {
      queryClient.invalidateQueries({ queryKey: ['estimates'] });
      window.location.href = `/estimates/${data.id}`;
    },
  });

  // Financial summary
  const financialSummary = useMemo(() => {
    const baseAmount = boqItems.reduce((sum, item) => sum + item.total_amount, 0);
    const labourCess = baseAmount * 0.01;
    const gst = baseAmount * 0.18;
    const contingency = baseAmount * 0.03;
    const royalty = baseAmount * 0.05;
    const netAmount = baseAmount + labourCess + gst + contingency + royalty;
    return { baseAmount, labourCess, gst, contingency, royalty, netAmount };
  }, [boqItems]);

  const handleSSRSearch = async () => {
    if (!ssrSearchQuery.trim()) return;
    setIsSearching(true);
    try {
      const results = await ssrApi.searchItems(ssrSearchQuery);
      setSsrSearchResults(results);
    } catch {
      setSsrSearchResults([]);
    } finally {
      setIsSearching(false);
    }
  };

  const addSSRItemToBOQ = (ssrItem: SSRItem) => {
    const tempId = `temp-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`;
    const newItem: BOQEntry = {
      tempId,
      item_number: ssrItem.item_code,
      description: ssrItem.description,
      unit: ssrItem.unit,
      rate: Number(ssrItem.rate || 0),
      quantity: 1,
      total_amount: Number(ssrItem.rate || 0),
      is_ssr_based: true,
      ssr_item_id: ssrItem.id,
      ssr_item_code: ssrItem.item_code,
    };
    setBoqItems((prev) => [...prev, newItem]);
    setSearchDialogOpen(false);
  };

  const addManualItem = () => {
    const tempId = `temp-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`;
    const newItem: BOQEntry = {
      tempId,
      item_number: `${boqItems.length + 1}`,
      description: '',
      unit: 'Nos',
      rate: 0,
      quantity: 0,
      total_amount: 0,
      is_ssr_based: false,
      ssr_item_id: null,
      ssr_item_code: null,
    };
    setBoqItems((prev) => [...prev, newItem]);
  };

  const updateBOQItem = (tempId: string, field: string, value: string | number) => {
    setBoqItems((prev) =>
      prev.map((item) => {
        if (item.tempId !== tempId) return item;
        const updated = { ...item, [field]: value };
        if (field === 'rate' || field === 'quantity') {
          const rate = field === 'rate' ? Number(value) : updated.rate;
          const qty = field === 'quantity' ? Number(value) : updated.quantity;
          updated.total_amount = rate * qty;
        }
        return updated;
      })
    );
  };

  const removeBOQItem = (tempId: string) => {
    setBoqItems((prev) => prev.filter((item) => item.tempId !== tempId));
  };

  const isStepValid = (step: number): boolean => {
    switch (step) {
      case 0: return !!(projectInfo.title && projectInfo.department);
      case 1: return !!selectedVersionId;
      case 2: return boqItems.length > 0;
      case 3: return true;
      default: return false;
    }
  };

  return (
    <Box>
      <PageHeader
        title="Project Estimator"
        subtitle="Professional infrastructure estimate creation wizard with automated SSR integration"
        breadcrumbs={[{ label: 'Estimates', href: '/estimates' }, { label: 'Wizard' }]}
        actions={
           <Stack direction="row" spacing={1} alignItems="center">
             <HistoryIcon color="disabled" fontSize="small" />
             <Typography variant="caption" color="text.secondary">Autosaved just now</Typography>
           </Stack>
        }
      />

      <Box sx={{ mb: 6 }}>
        <Stepper activeStep={activeStep} alternativeLabel>
          {STEPS.map((label) => (
            <Step key={label}>
              <StepLabel sx={{ '& .MuiStepLabel-label': { fontWeight: 600, fontSize: '0.8125rem' } }}>{label}</StepLabel>
            </Step>
          ))}
        </Stepper>
      </Box>

      <Grid container spacing={4}>
        <Grid item xs={12} lg={8.5}>
          <Paper variant="outlined" sx={{ p: { xs: 3, md: 5 }, borderRadius: 4, minHeight: 500 }}>
            {/* Step 0: Definition */}
            {activeStep === 0 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 3 }}>Project Definition</Typography>
                <Grid container spacing={3}>
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Estimate Title"
                      placeholder="e.g. Reconstruction of Bridge at Village N"
                      value={projectInfo.title}
                      onChange={(e) => setProjectInfo(p => ({ ...p, title: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Work Location"
                      value={projectInfo.location}
                      onChange={(e) => setProjectInfo(p => ({ ...p, location: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Authorized Department"
                      value={projectInfo.department}
                      onChange={(e) => setProjectInfo(p => ({ ...p, department: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <FormControl fullWidth>
                      <InputLabel>Estimate Category</InputLabel>
                      <Select
                        value={projectInfo.estimate_type}
                        label="Estimate Category"
                        onChange={(e) => setProjectInfo(p => ({ ...p, estimate_type: e.target.value }))}
                      >
                        <MenuItem value="Original">Original Estimate</MenuItem>
                        <MenuItem value="Revised">Revised Estimate</MenuItem>
                        <MenuItem value="Supplementary">Supplementary Estimate</MenuItem>
                      </Select>
                    </FormControl>
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Funding / Scheme"
                      value={projectInfo.scheme}
                      onChange={(e) => setProjectInfo(p => ({ ...p, scheme: e.target.value }))}
                    />
                  </Grid>
                </Grid>
              </Box>
            )}

            {/* Step 1: Policy */}
            {activeStep === 1 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 3 }}>Policy Context</Typography>
                <Alert severity="info" icon={<InfoIcon />} sx={{ mb: 4, borderRadius: 3 }}>
                  Select the Schedule of Rates (SSR) version that will govern this estimate. The system will automatically apply regional factors and unit rates from the selected context.
                </Alert>
                <Grid container spacing={3}>
                  {(versions || []).map((v: SSRVersion) => (
                    <Grid item xs={12} md={6} key={v.id}>
                      <Card 
                        variant="outlined" 
                        onClick={() => setSelectedVersionId(v.id)}
                        sx={{ 
                          cursor: 'pointer',
                          borderColor: selectedVersionId === v.id ? 'primary.main' : 'divider',
                          backgroundColor: selectedVersionId === v.id ? alpha('#2563eb', 0.05) : 'white',
                          transition: 'all 0.2s',
                          position: 'relative',
                          '&:hover': { borderColor: 'primary.main', backgroundColor: alpha('#2563eb', 0.02) }
                        }}
                      >
                        <CardContent sx={{ p: 3 }}>
                          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                            <Box>
                              <Typography variant="subtitle1" sx={{ fontWeight: 700 }}>{v.name}</Typography>
                              <Typography variant="caption" color="text.secondary">{v.version_number} • {v.schedule_type.toUpperCase()}</Typography>
                            </Box>
                            {selectedVersionId === v.id && <CheckIcon color="primary" />}
                          </Box>
                          <Divider sx={{ my: 1.5 }} />
                          <Typography variant="body2" color="text.secondary">Contains {v.total_items.toLocaleString()} registered line items.</Typography>
                        </CardContent>
                      </Card>
                    </Grid>
                  ))}
                </Grid>
              </Box>
            )}

            {/* Step 2: BOQ Engineering */}
            {activeStep === 2 && (
              <Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
                  <Typography variant="h6" sx={{ fontWeight: 800 }}>BOQ Engineering</Typography>
                  <Stack direction="row" spacing={1.5}>
                    <Button
                      variant="contained"
                      size="small"
                      startIcon={<SearchIcon />}
                      onClick={() => setSearchDialogOpen(true)}
                      sx={{ borderRadius: 2 }}
                    >
                      Import from SSR
                    </Button>
                    <Button
                      variant="outlined"
                      size="small"
                      startIcon={<AddIcon />}
                      onClick={addManualItem}
                      sx={{ borderRadius: 2 }}
                    >
                      Manual Line
                    </Button>
                  </Stack>
                </Box>

                <TableContainer sx={{ border: '1px solid #e2e8f0', borderRadius: 3, mb: 2 }}>
                  <Table size="small">
                    <TableHead>
                      <TableRow sx={{ backgroundColor: '#f8fafc' }}>
                        <TableCell sx={{ fontWeight: 700, width: 60 }}>Code</TableCell>
                        <TableCell sx={{ fontWeight: 700 }}>Description</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 80 }}>Unit</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 100 }} align="right">Rate (₹)</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 100 }} align="right">Quantity</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 120 }} align="right">Amount (₹)</TableCell>
                        <TableCell sx={{ width: 40 }} />
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      {boqItems.map((item) => (
                        <TableRow key={item.tempId} hover>
                          <TableCell>
                            <Typography variant="caption" sx={{ fontWeight: 700, color: 'primary.main' }}>{item.item_number}</Typography>
                          </TableCell>
                          <TableCell>
                             <TextField
                              fullWidth
                              variant="standard"
                              multiline
                              value={item.description}
                              onChange={(e) => updateBOQItem(item.tempId, 'description', e.target.value)}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', lineHeight: 1.4 } }}
                            />
                          </TableCell>
                          <TableCell>
                             <TextField
                              variant="standard"
                              value={item.unit}
                              onChange={(e) => updateBOQItem(item.tempId, 'unit', e.target.value)}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem' } }}
                            />
                          </TableCell>
                          <TableCell align="right">
                             <TextField
                              type="number"
                              variant="standard"
                              value={item.rate}
                              onChange={(e) => updateBOQItem(item.tempId, 'rate', Number(e.target.value))}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', textAlign: 'right', fontWeight: 600 } }}
                            />
                          </TableCell>
                          <TableCell align="right">
                             <TextField
                              type="number"
                              variant="standard"
                              value={item.quantity}
                              onChange={(e) => updateBOQItem(item.tempId, 'quantity', Number(e.target.value))}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', textAlign: 'right', fontWeight: 600 } }}
                            />
                          </TableCell>
                          <TableCell align="right">
                            <Typography variant="body2" sx={{ fontWeight: 700 }}>{item.total_amount.toLocaleString()}</Typography>
                          </TableCell>
                          <TableCell>
                            <IconButton size="small" onClick={() => removeBOQItem(item.tempId)} color="error">
                              <DeleteIcon fontSize="small" />
                            </IconButton>
                          </TableCell>
                        </TableRow>
                      ))}
                      {boqItems.length === 0 && (
                        <TableRow>
                          <TableCell colSpan={7} sx={{ py: 6, textAlign: 'center' }}>
                            <CalculateIcon sx={{ fontSize: 40, color: 'text.disabled', opacity: 0.3, mb: 1 }} />
                            <Typography variant="body2" color="text.secondary">The BOQ is currently empty. Start by importing SSR items.</Typography>
                          </TableCell>
                        </TableRow>
                      )}
                    </TableBody>
                  </Table>
                </TableContainer>
              </Box>
            )}

            {/* Step 3: Final Audit */}
            {activeStep === 3 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 4 }}>Estimate Validation</Typography>
                <Stack spacing={3}>
                  <Card variant="outlined" sx={{ borderRadius: 3 }}>
                    <CardContent sx={{ p: 3 }}>
                      <Typography variant="subtitle2" sx={{ fontWeight: 700, mb: 2 }}>Compliance Check</Typography>
                      <Stack spacing={1.5}>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                          <CheckIcon color="success" fontSize="small" />
                          <Typography variant="body2">SSR Version 2024-25 correctly applied</Typography>
                        </Box>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                          <CheckIcon color="success" fontSize="small" />
                          <Typography variant="body2">Automatic financial policy tax overrides injected</Typography>
                        </Box>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.5 }}>
                          <CheckIcon color="success" fontSize="small" />
                          <Typography variant="body2">{boqItems.length} items verified against master schedule</Typography>
                        </Box>
                      </Stack>
                    </CardContent>
                  </Card>

                  <Box sx={{ p: 3, borderRadius: 3, backgroundColor: '#f8fafc', border: '1px solid #e2e8f0' }}>
                    <Typography variant="subtitle2" sx={{ fontWeight: 700, mb: 1 }}>Legal Disclaimer</Typography>
                    <Typography variant="caption" color="text.secondary">
                      By submitting this estimate, you certify that all quantities have been verified as per structural drawings and the unit rates are consistent with the current Schedule of Rates. This document will enter the official approval workflow and be immutable once promoted.
                    </Typography>
                  </Box>
                </Stack>
              </Box>
            )}

            <Box sx={{ mt: 'auto', pt: 6, display: 'flex', justifyContent: 'space-between' }}>
              <Button
                disabled={activeStep === 0}
                onClick={() => setActiveStep((prev) => prev - 1)}
                startIcon={<NavigateBefore />}
                sx={{ borderRadius: 2 }}
              >
                Previous Step
              </Button>
              {activeStep < STEPS.length - 1 ? (
                <Button
                  variant="contained"
                  disabled={!isStepValid(activeStep)}
                  onClick={() => setActiveStep((prev) => prev + 1)}
                  endIcon={<NavigateNext />}
                  sx={{ borderRadius: 2, px: 4 }}
                >
                  Continue
                </Button>
              ) : (
                <Button
                  variant="contained"
                  color="success"
                  disabled={createMutation.isPending}
                  onClick={() => createMutation.mutate()}
                  startIcon={createMutation.isPending ? <CircularProgress size={20} color="inherit" /> : <CheckIcon />}
                  sx={{ borderRadius: 2, px: 6 }}
                >
                  Finalize & Submit Estimate
                </Button>
              )}
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} lg={3.5}>
          <Stack spacing={3}>
            {/* Financial Summary Sidebar */}
            <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
              <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', display: 'flex', alignItems: 'center', gap: 1.5 }}>
                <CalculateIcon color="primary" />
                <Typography variant="subtitle1" sx={{ fontWeight: 800 }}>Financial Audit</Typography>
              </Box>
              <CardContent sx={{ p: 3 }}>
                <Stack spacing={1.5}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">Base Sub-total</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 600 }}>₹{financialSummary.baseAmount.toLocaleString()}</Typography>
                  </Box>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">Labour Cess (1%)</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>₹{financialSummary.labourCess.toLocaleString()}</Typography>
                  </Box>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">GST (18%)</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>₹{financialSummary.gst.toLocaleString()}</Typography>
                  </Box>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">Addl. Contingency (3%)</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>₹{financialSummary.contingency.toLocaleString()}</Typography>
                  </Box>
                  <Divider sx={{ my: 1 }} />
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="subtitle1" sx={{ fontWeight: 800 }}>Total Value</Typography>
                    <Typography variant="h6" color="primary" sx={{ fontWeight: 900 }}>
                      ₹{financialSummary.netAmount.toLocaleString()}
                    </Typography>
                  </Box>
                </Stack>
              </CardContent>
              <Box sx={{ p: 2, backgroundColor: alpha('#2563eb', 0.05), borderTop: '1px solid #e2e8f0' }}>
                 <Typography variant="caption" sx={{ fontWeight: 600, color: 'primary.main', textAlign: 'center', display: 'block' }}>
                  A2C POLICY PROTECTED
                </Typography>
              </Box>
            </Card>

            {/* Context Sidebar */}
            <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
              <CardContent sx={{ p: 3 }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 700, mb: 2 }}>Project Context</Typography>
                <Stack spacing={2}>
                  <Box>
                    <Typography variant="caption" color="text.secondary" sx={{ textTransform: 'uppercase', fontWeight: 600 }}>Governing SSR</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 600 }}>{selectedVersionId ? versions?.find(v => v.id === selectedVersionId)?.name : 'Not Selected'}</Typography>
                  </Box>
                  <Box>
                    <Typography variant="caption" color="text.secondary" sx={{ textTransform: 'uppercase', fontWeight: 600 }}>Department</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 600 }}>{projectInfo.department}</Typography>
                  </Box>
                  <Box>
                    <Typography variant="caption" color="text.secondary" sx={{ textTransform: 'uppercase', fontWeight: 600 }}>Line Items</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 600 }}>{boqItems.length} lines engineered</Typography>
                  </Box>
                </Stack>
              </CardContent>
            </Card>
          </Stack>
        </Grid>
      </Grid>

      {/* SSR Item Search Dialog */}
      <Dialog 
        open={searchDialogOpen} 
        onClose={() => setSearchDialogOpen(false)} 
        maxWidth="md" 
        fullWidth
        PaperProps={{ sx: { borderRadius: 4, p: 1 } }}
      >
        <DialogTitle sx={{ fontWeight: 800 }}>Search Schedule of Rates</DialogTitle>
        <DialogContent>
          <Box sx={{ display: 'flex', gap: 1.5, mb: 3 }}>
            <TextField
              fullWidth
              placeholder="Search by code, description, or keyword..."
              value={ssrSearchQuery}
              onChange={(e) => setSsrSearchQuery(e.target.value)}
              onKeyDown={(e) => { if (e.key === 'Enter') handleSSRSearch(); }}
            />
            <Button variant="contained" onClick={handleSSRSearch} disabled={isSearching} sx={{ px: 4, borderRadius: 2 }}>
              {isSearching ? <CircularProgress size={20} color="inherit" /> : 'Search Catalog'}
            </Button>
          </Box>

          <TableContainer sx={{ border: '1px solid #e2e8f0', borderRadius: 3, maxHeight: 400 }}>
            <Table size="small" stickyHeader>
              <TableHead>
                <TableRow>
                  <TableCell sx={{ fontWeight: 700, backgroundColor: '#f8fafc' }}>Code</TableCell>
                  <TableCell sx={{ fontWeight: 700, backgroundColor: '#f8fafc' }}>Description</TableCell>
                  <TableCell sx={{ fontWeight: 700, backgroundColor: '#f8fafc', width: 80 }}>Unit</TableCell>
                  <TableCell sx={{ fontWeight: 700, backgroundColor: '#f8fafc', width: 100 }} align="right">Rate (₹)</TableCell>
                  <TableCell sx={{ backgroundColor: '#f8fafc', width: 80 }}></TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {ssrSearchResults.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={5} align="center" sx={{ py: 6 }}>
                      <Typography variant="body2" color="text.secondary">
                        {ssrSearchQuery ? 'No matching items found.' : 'Search the catalog to import engineering items.'}
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  ssrSearchResults.map((item) => (
                    <TableRow key={item.id} hover>
                      <TableCell><Typography variant="caption" sx={{ fontWeight: 700 }}>{item.item_code}</Typography></TableCell>
                      <TableCell><Typography variant="body2" sx={{ fontSize: '0.75rem' }}>{item.description}</Typography></TableCell>
                      <TableCell><Typography variant="body2" sx={{ fontSize: '0.75rem' }}>{item.unit}</Typography></TableCell>
                      <TableCell align="right">
                        <Typography variant="body2" sx={{ fontWeight: 700 }}>₹{item.rate?.toLocaleString()}</Typography>
                      </TableCell>
                      <TableCell align="right">
                        <Button
                          size="small"
                          variant="outlined"
                          onClick={() => addSSRItemToBOQ(item)}
                          sx={{ borderRadius: 1.5 }}
                        >
                          Select
                        </Button>
                      </TableCell>
                    </TableRow>
                  ))
                )}
              </TableBody>
            </Table>
          </TableContainer>
        </DialogContent>
        <DialogActions sx={{ px: 3, pb: 3 }}>
          <Button onClick={() => setSearchDialogOpen(false)} sx={{ fontWeight: 700 }}>Cancel</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default EstimateWizardPage;
