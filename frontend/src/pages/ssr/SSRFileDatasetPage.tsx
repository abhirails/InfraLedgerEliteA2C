import React, { useState, useEffect } from "react";
import {
  Box,
  Paper,
  Typography,
  Select,
  MenuItem,
  TextField,
  Button,
  Chip,
  Tabs,
  Tab,
  Table,
  TableHead,
  TableBody,
  TableRow,
  TableCell,
  Stack,
  Divider,
  List,
  ListItemButton,
  ListItemText,
  ListItemIcon,
  FormControl,
  InputLabel,
  Card,
  CardContent,
  Grid,
  Tooltip,
  TablePagination,
} from "@mui/material";
import {
  Storage as DatasetIcon,
  ViewModule as GroupIcon,
  ListAlt as RowsIcon,
  Code as JsonIcon,
  Schema as SchemaIcon,
  Build as BuildIcon,
  OpenInNew as OpenInNewIcon,
  Search as SearchIcon,
  FilterList as FilterIcon,
  CheckCircle as SuccessIcon,
  Error as ErrorIcon,
  Sync as ProcessingIcon,
} from "@mui/icons-material";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useTheme, alpha } from "@mui/material/styles";
import { ssrApi } from "../../services/ssrApi";
import LoadingState from "../../components/common/LoadingState";
import ErrorState from "../../components/common/ErrorState";
import EmptyState from "../../components/common/EmptyState";
import WorkspaceShell from "../../components/layout/WorkspaceShell";
import { 
  SSRSourceFile, 
  SSRFileDataset, 
  SSRTableGroup, 
  SSRNormalizedTableRow 
} from "../../types/ssr";

const SSRFileDatasetPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const theme = useTheme();

  const sourceFileIdFromUrl = searchParams.get("sourceFile");
  const datasetIdFromUrl = searchParams.get("datasetId");

  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [loadingFiles, setLoadingFiles] = useState(true);
  
  const [dataset, setDataset] = useState<SSRFileDataset | null>(null);
  const [loadingDataset, setLoadingDataset] = useState(false);
  
  const [groups, setGroups] = useState<SSRTableGroup[]>([]);
  const [selectedGroupId, setSelectedGroupId] = useState<number | null>(null);
  
  const [rows, setRows] = useState<SSRNormalizedTableRow[]>([]);
  const [totalRows, setTotalRows] = useState(0);
  const [loadingRows, setLoadingRows] = useState(false);
  
  const [activeTab, setActiveTab] = useState(0);
  const [searchQuery, setSearchQuery] = useState("");
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(50);
  
  const [isBuilding, setIsBuilding] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const selectedSourceId = sourceFileIdFromUrl ? Number(sourceFileIdFromUrl) : null;

  useEffect(() => {
    loadSourceFiles();
  }, []);

  useEffect(() => {
    if (selectedSourceId) {
      loadDatasetBySource(selectedSourceId);
    } else if (datasetIdFromUrl) {
      loadDataset(Number(datasetIdFromUrl));
    }
  }, [selectedSourceId, datasetIdFromUrl]);

  useEffect(() => {
    if (dataset) {
      loadGroups(dataset.id);
    }
  }, [dataset]);

  useEffect(() => {
    if (selectedGroupId) {
      loadRows(selectedGroupId, page, rowsPerPage, searchQuery);
    }
  }, [selectedGroupId, page, rowsPerPage, searchQuery]);

  // Status Polling for Background Builds
  useEffect(() => {
    if (!dataset || dataset.status !== 'processing') return;

    const interval = window.setInterval(() => {
      // Reload summary to check status
      if (selectedSourceId) {
        loadDatasetBySource(selectedSourceId);
      } else if (dataset.id) {
        loadDataset(dataset.id);
      }
    }, 5000);

    return () => window.clearInterval(interval);
  }, [dataset?.id, dataset?.status, selectedSourceId]);

  const loadSourceFiles = async () => {
    try {
      setLoadingFiles(true);
      const files = await ssrApi.getSourceFiles();
      setSourceFiles(files);
    } catch (err) {
      console.error("Failed to load source files", err);
    } finally {
      setLoadingFiles(false);
    }
  };

  const loadDatasetBySource = async (sourceId: number) => {
    try {
      setLoadingDataset(true);
      setError(null);
      const ds = await ssrApi.dataset.getBySourceFile(sourceId);
      setDataset(ds);
    } catch (err: any) {
      console.error("Failed to load dataset", err);
      setError(err?.response?.data?.error || "Failed to load dataset summary");
    } finally {
      setLoadingDataset(false);
    }
  };

  const loadDataset = async (id: number) => {
    try {
      setLoadingDataset(true);
      setError(null);
      const ds = await ssrApi.dataset.get(id);
      setDataset(ds);
    } catch (err: any) {
      console.error("Failed to load dataset", err);
      setError(err?.response?.data?.error || "Failed to load dataset detail");
    } finally {
      setLoadingDataset(false);
    }
  };

  const loadGroups = async (id: number) => {
    try {
      const gList = await ssrApi.dataset.getGroups(id);
      setGroups(gList);
      if (gList.length > 0 && !selectedGroupId) {
        setSelectedGroupId(gList[0].id);
      }
    } catch (err) {
      console.error("Failed to load groups", err);
    }
  };

  const loadRows = async (groupId: number, p: number, rpp: number, q: string) => {
    try {
      setLoadingRows(true);
      const response = await ssrApi.dataset.getGroupRows(groupId, {
        limit: rpp,
        offset: p * rpp,
        search: q,
      });
      setRows(response.rows);
      setTotalRows(response.count);
    } catch (err) {
      console.error("Failed to load rows", err);
    } finally {
      setLoadingRows(false);
    }
  };

  const handleBuildDataset = async () => {
    if (!selectedSourceId) return;
    try {
      setIsBuilding(true);
      setError(null);
      // Backend build is now async (returns 202 Accepted)
      const response = await ssrApi.dataset.build(selectedSourceId);
      
      // Update local state with the initial processing dataset
      if (response && response.dataset) {
        setDataset(response.dataset);
      } else if (response) {
        // Fallback for older API versions or direct returns
        setDataset(response);
      }
      
      // Start polling happens automatically due to useEffect on dataset.status
    } catch (err: any) {
      console.error("Build failed", err);
      setError(err?.response?.data?.error || "Failed to start file dataset build. Ensure tables are extracted first.");
    } finally {
      setIsBuilding(false);
    }
  };

  const handleStopBuild = async () => {
    if (!dataset) return;
    try {
      setIsBuilding(true);
      await ssrApi.dataset.stop(dataset.id);
      await loadDataset(dataset.id);
    } catch (err: any) {
      console.error("Stop build failed", err);
    } finally {
      setIsBuilding(false);
    }
  };

  const handleSourceChange = (event: any) => {
    const id = event.target.value;
    setSearchParams({ sourceFile: String(id) });
    setDataset(null);
    setGroups([]);
    setRows([]);
    setSelectedGroupId(null);
    setPage(0);
  };

  const selectedGroup = groups.find(g => g.id === selectedGroupId);

  const renderStatusChip = (status: string) => {
    switch (status) {
      case 'ready':
        return <Chip icon={<SuccessIcon />} label="Ready" color="success" size="small" />;
      case 'processing':
        return <Chip icon={<ProcessingIcon sx={{ animation: 'spin 2s linear infinite' }} />} label="Processing" color="primary" size="small" />;
      case 'failed':
        return <Chip icon={<ErrorIcon />} label="Failed" color="error" size="small" />;
      default:
        return <Chip label={status} size="small" />;
    }
  };

  const renderContent = () => {
    if (!selectedGroup) return <EmptyState title="Select a table group" />;

    if (activeTab === 0) {
      const getColumnsForGroup = (group: SSRTableGroup) => {
        return group.canonical_headers.map(key => ({
          key,
          label: key.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())
        }));
      };

      const buildColumnsFromRows = (rows: SSRNormalizedTableRow[]) => {
        if (!rows || rows.length === 0) return [];
        const keys = new Set<string>();
        
        rows.forEach((row) => {
          if (row.row_data && typeof row.row_data === "object") {
            Object.keys(row.row_data).forEach((key) => {
              if (!key.startsWith("_")) keys.add(key);
            });
          }
        });

        // Add core fields if present
        ['item_no', 'description', 'unit', 'rate'].forEach(k => {
          if (rows.some(r => r[k as keyof SSRNormalizedTableRow])) keys.add(k);
        });

        return Array.from(keys).map((key) => ({
          key,
          label: key.replace(/_/g, ' ').toUpperCase()
        }));
      };

      const columns = rows.length > 0 ? buildColumnsFromRows(rows) : getColumnsForGroup(selectedGroup);

      return (
        <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
          <Box sx={{ p: 2, borderBottom: '1px solid', borderColor: 'divider' }}>
            <TextField
              size="small"
              placeholder="Search in this group..."
              value={searchQuery}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setPage(0);
              }}
              InputProps={{ startAdornment: <SearchIcon sx={{ mr: 1, color: 'text.secondary' }} /> }}
              fullWidth
            />
          </Box>
          <Box sx={{ flexGrow: 1, overflow: 'auto' }}>
            {loadingRows ? (
              <LoadingState message="Loading rows..." />
            ) : rows.length === 0 ? (
              <EmptyState title="No rows found" />
            ) : (
              <Table size="small" stickyHeader>
                <TableHead>
                  <TableRow>
                    {columns.map(col => (
                      <TableCell key={col.key} sx={{ fontWeight: 700, backgroundColor: 'background.paper', whiteSpace: 'nowrap' }}>
                        {col.label}
                      </TableCell>
                    ))}
                    <TableCell sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>Source</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {rows.map((row) => (
                    <TableRow key={row.id} hover>
                      {columns.map(col => {
                        const val = row.row_data[col.key] || (row as any)[col.key];
                        const rawCells = (row.row_data as any)._raw_cells;
                        
                        return (
                          <TableCell key={col.key}>
                            {val !== undefined && val !== null && val !== "" ? (
                              col.key === 'rate' ? Number(val).toLocaleString() : String(val)
                            ) : (
                              rawCells ? (
                                <Tooltip title={`Raw data fallback: ${rawCells.join(' | ')}`}>
                                  <Typography variant="caption" color="text.disabled" sx={{ fontStyle: 'italic' }}>
                                    [raw]
                                  </Typography>
                                </Tooltip>
                              ) : '-'
                            )}
                          </TableCell>
                        );
                      })}
                      <TableCell>
                        <Tooltip title="View Source Page">
                          <Button
                            size="small"
                            variant="text"
                            onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}&page=${row.page_number}&view=split`)}
                            sx={{ minWidth: 0, py: 0 }}
                          >
                            P.{row.page_number}
                          </Button>
                        </Tooltip>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            )}
          </Box>
          <TablePagination
            component="div"
            count={totalRows}
            page={page}
            onPageChange={(_, p) => setPage(p)}
            rowsPerPage={rowsPerPage}
            onRowsPerPageChange={(e) => {
              setRowsPerPage(parseInt(e.target.value, 10));
              setPage(0);
            }}
          />
        </Box>
      );
    }

    if (activeTab === 1) {
      return (
        <Box sx={{ p: 2, backgroundColor: '#1e293b', color: '#e2e8f0', height: '100%', overflow: 'auto' }}>
          <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
            {JSON.stringify(rows.map(r => r.raw_row_data), null, 2)}
          </pre>
        </Box>
      );
    }

    if (activeTab === 2) {
      return (
        <Box sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>Canonical Schema</Typography>
          <Divider sx={{ mb: 2 }} />
          <Grid container spacing={2}>
            {selectedGroup.canonical_headers.map(h => (
              <Grid item xs={12} sm={6} md={4} key={h}>
                <Card variant="outlined">
                  <CardContent sx={{ py: 1.5, '&:last-child': { pb: 1.5 } }}>
                    <Typography variant="subtitle2" color="primary">{h}</Typography>
                    <Typography variant="caption" color="text.secondary">
                      Aliases: {Object.keys(selectedGroup.header_aliases).filter(k => selectedGroup.header_aliases[k] === h).join(', ') || 'None'}
                    </Typography>
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Box>
      );
    }

    return (
      <Box sx={{ p: 3 }}>
        <Typography variant="h6" gutterBottom>Group Metadata</Typography>
        <Divider sx={{ mb: 2 }} />
        <Stack spacing={2}>
          <Box>
            <Typography variant="overline">AI Reasoning</Typography>
            <Paper variant="outlined" sx={{ p: 2, bgcolor: alpha(theme.palette.info.main, 0.05) }}>
              <Typography variant="body2">{selectedGroup.ai_reasoning || "Rule-based classification"}</Typography>
            </Paper>
          </Box>
          <Box>
            <Typography variant="overline">Confidence</Typography>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <Typography variant="h4">{(selectedGroup.confidence * 100).toFixed(1)}%</Typography>
              {selectedGroup.confidence > 0.8 ? <SuccessIcon color="success" /> : <ErrorIcon color="warning" />}
            </Box>
          </Box>
        </Stack>
      </Box>
    );
  };

  return (
    <WorkspaceShell
      title="SSR File Dataset Builder"
      subtitle={dataset ? dataset.name : "Transform extracted tables into structured logical datasets"}
      actions={
        <Stack direction="row" spacing={2} alignItems="center">
          <FormControl size="small" sx={{ minWidth: 200 }}>
            <InputLabel>Source File</InputLabel>
            <Select
              value={selectedSourceId || ""}
              label="Source File"
              onChange={handleSourceChange}
            >
              {sourceFiles.map(file => (
                <MenuItem key={file.id} value={file.id}>
                  {file.file_name}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
          
          {selectedSourceId && (
            <Stack direction="row" spacing={1}>
              {dataset?.status === "processing" && (
                <Button
                  variant="outlined"
                  color="error"
                  size="small"
                  onClick={handleStopBuild}
                  disabled={isBuilding}
                >
                  Stop Build
                </Button>
              )}
              <Button
                variant="contained"
                size="small"
                startIcon={dataset?.status === "processing" ? <ProcessingIcon sx={{ animation: 'spin 2s linear infinite' }} /> : <BuildIcon />}
                onClick={handleBuildDataset}
                disabled={isBuilding || dataset?.status === "processing"}
                sx={{ fontWeight: 700 }}
              >
                {dataset?.status === "processing" ? "Building..." : dataset ? "Rebuild Dataset" : "Build Dataset"}
              </Button>
            </Stack>
          )}
        </Stack>
      }
    >
      {!selectedSourceId ? (
        <EmptyState
          title="Select a source file"
          description="Choose an uploaded SSR file to build or view its structured dataset."
        />
      ) : loadingDataset ? (
        <LoadingState message="Checking for existing dataset..." />
      ) : error ? (
        <Box sx={{ p: 4 }}>
          <ErrorState message={error} />
          <Box sx={{ mt: 2, textAlign: 'center' }}>
            <Button variant="contained" onClick={handleBuildDataset}>Try Build Dataset Now</Button>
          </Box>
        </Box>
      ) : !dataset ? (
        <EmptyState
          title="No Dataset Found"
          description="This file has not been processed into a structured dataset yet. Click 'Build Dataset' to start."
          actionLabel="Build Dataset"
          onAction={handleBuildDataset}
        />
      ) : dataset.status === "processing" ? (
        <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', p: 4, textAlign: 'center' }}>
          <ProcessingIcon sx={{ fontSize: 64, color: 'primary.main', mb: 2, animation: 'spin 2s linear infinite' }} />
          <Typography variant="h5" gutterBottom>Building Your Dataset</Typography>
          <Typography variant="body1" color="text.secondary" sx={{ mb: 3, maxWidth: 500 }}>
            Our AI is currently grouping and normalizing {dataset.total_tables || "your"} tables. 
            This process takes about 30-90 seconds depending on the document size.
          </Typography>
          <Box sx={{ mb: 3 }}>
            <Button variant="outlined" color="error" onClick={handleStopBuild} disabled={isBuilding}>
              Cancel Build
            </Button>
          </Box>
          <LoadingState message="Classifying tables and normalizing rows in background..." />
        </Box>
      ) : (
        <Box sx={{ display: 'flex', height: '100%', overflow: 'hidden' }}>
          {/* Sidebar: Groups */}
          <Box sx={{ width: 300, borderRight: '1px solid', borderColor: 'divider', display: 'flex', flexDirection: 'column' }}>
            <Box sx={{ p: 2 }}>
              <Typography variant="overline" sx={{ fontWeight: 700 }}>Dataset Summary</Typography>
              <Grid container spacing={1} sx={{ mt: 0.5 }}>
                <Grid item xs={6}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{dataset.total_groups}</Typography>
                    <Typography variant="caption">Groups</Typography>
                  </Card>
                </Grid>
                <Grid item xs={6}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{dataset.total_rows}</Typography>
                    <Typography variant="caption">Rows</Typography>
                  </Card>
                </Grid>
              </Grid>
              <Box sx={{ mt: 2, display: 'flex', justifyContent: 'center' }}>
                {renderStatusChip(dataset.status)}
              </Box>
            </Box>
            
            <Divider />
            
            <List sx={{ flexGrow: 1, overflow: 'auto', p: 0 }}>
              <Box sx={{ px: 2, py: 1, bgcolor: alpha(theme.palette.action.disabledBackground, 0.05) }}>
                <Typography variant="caption" fontWeight={700} color="text.secondary">TABLE GROUPS</Typography>
              </Box>
              {groups.map(g => (
                <ListItemButton
                  key={g.id}
                  selected={selectedGroupId === g.id}
                  onClick={() => {
                    setSelectedGroupId(g.id);
                    setPage(0);
                  }}
                  sx={{
                    borderLeft: selectedGroupId === g.id ? '4px solid' : '4px solid transparent',
                    borderLeftColor: 'primary.main',
                  }}
                >
                  <ListItemIcon sx={{ minWidth: 36 }}>
                    <GroupIcon fontSize="small" color={selectedGroupId === g.id ? "primary" : "action"} />
                  </ListItemIcon>
                  <ListItemText
                    primary={g.display_name}
                    secondary={`${g.row_count} rows in ${g.table_count} tables`}
                    primaryTypographyProps={{ variant: 'body2', fontWeight: selectedGroupId === g.id ? 700 : 400 }}
                    secondaryTypographyProps={{ variant: 'caption', component: 'div' }}
                  />
                </ListItemButton>
              ))}
            </List>
            
            <Divider />
            <Box sx={{ p: 2 }}>
              <Stack spacing={1}>
                <Button 
                  fullWidth 
                  size="small" 
                  startIcon={<OpenInNewIcon />} 
                  variant="outlined"
                  onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}`)}
                >
                  Open Explorer
                </Button>
                <Button 
                  fullWidth 
                  size="small" 
                  startIcon={<RowsIcon />} 
                  variant="outlined"
                  onClick={() => navigate(`/ssr/extracted-tables?sourceFile=${selectedSourceId}`)}
                >
                  View Raw Tables
                </Button>
              </Stack>
            </Box>
          </Box>

          {/* Main Content */}
          <Box sx={{ flexGrow: 1, display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
            <Box sx={{ px: 3, pt: 1, borderBottom: '1px solid', borderColor: 'divider', bgcolor: '#fcfcfc' }}>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 1 }}>
                <Box>
                  <Typography variant="h6" sx={{ fontWeight: 800 }}>
                    {selectedGroup?.display_name || "Select Group"}
                  </Typography>
                  <Typography variant="caption" color="text.secondary">
                    Logical Dataset ID: {dataset.id} • Group Key: {selectedGroup?.group_key}
                  </Typography>
                </Box>
                <Tabs value={activeTab} onChange={(_, v) => setActiveTab(v)} sx={{ minHeight: 40 }}>
                  <Tab label="Normalized Rows" icon={<RowsIcon sx={{ fontSize: 18 }} />} iconPosition="start" sx={{ minHeight: 40 }} />
                  <Tab label="Raw JSON" icon={<JsonIcon sx={{ fontSize: 18 }} />} iconPosition="start" sx={{ minHeight: 40 }} />
                  <Tab label="Schema" icon={<SchemaIcon sx={{ fontSize: 18 }} />} iconPosition="start" sx={{ minHeight: 40 }} />
                  <Tab label="Intelligence" icon={<BuildIcon sx={{ fontSize: 18 }} />} iconPosition="start" sx={{ minHeight: 40 }} />
                </Tabs>
              </Box>
            </Box>
            <Box sx={{ flexGrow: 1, overflow: 'hidden' }}>
              {renderContent()}
            </Box>
          </Box>
        </Box>
      )}
      <style>{`
        @keyframes spin {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
      `}</style>
    </WorkspaceShell>
  );
};

export default SSRFileDatasetPage;
