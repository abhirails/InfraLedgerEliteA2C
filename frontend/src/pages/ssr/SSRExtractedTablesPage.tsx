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
} from "@mui/material";
import { 
  TableChart as TableIcon, 
  Article as MarkdownIcon, 
  Code as JsonIcon,
  FilterList as FilterIcon,
  OpenInNew as OpenInNewIcon,
  Assignment as PageIcon,
  Troubleshoot as ConfidenceIcon,
  Build as BuildIcon
} from "@mui/icons-material";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useTheme, alpha } from "@mui/material/styles";
import { ssrApi } from "../../services/ssrApi";
import LoadingState from "../../components/common/LoadingState";
import ErrorState from "../../components/common/ErrorState";
import EmptyState from "../../components/common/EmptyState";
import WorkspaceShell from "../../components/layout/WorkspaceShell";
import { SSRSourceFile, SSRExtractedTable } from "../../types/ssr";

const SSRExtractedTablesPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const theme = useTheme();
  
  const sourceFileIdFromUrl = searchParams.get("sourceFile");
  
  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [loadingFiles, setLoadingFiles] = useState(true);
  const [tables, setTables] = useState<SSRExtractedTable[]>([]);
  const [loadingTables, setLoadingTables] = useState(false);
  const [selectedTableId, setSelectedTableId] = useState<number | null>(null);
  const [activeTab, setActiveTab] = useState(0);
  
  // Filters
  const [pageFilter, setPageFilter] = useState("");
  const [typeFilter, setTypeFilter] = useState("");
  const [error, setError] = useState<string | null>(null);

  const selectedSourceId = sourceFileIdFromUrl ? Number(sourceFileIdFromUrl) : null;
  const isValidSourceFileId = selectedSourceId !== null && Number.isFinite(selectedSourceId) && selectedSourceId > 0;

  const isPageColumn = (header: string) => {
    const h = header.toLowerCase();
    return h === 'page' || h === 'page no' || h === 'page number';
  };

  const isContentColumn = (header: string) => {
    const h = header.toLowerCase();
    return h === 'content' || h === 'description' || h === 'classification' || h === 'particular';
  };

  const parsePageNumber = (value: any): number | null => {
    if (!value) return null;
    const str = String(value);
    // Extract first number found. Matches "7", "1 - 6", "Page 12", "40 - 43"
    const match = str.match(/\d+/);
    return match ? parseInt(match[0]) : null;
  };

  useEffect(() => {
    loadSourceFiles();
  }, []);

  useEffect(() => {
    if (isValidSourceFileId) {
      loadExtractedTables(selectedSourceId!);
    } else {
      setTables([]);
      setSelectedTableId(null);
    }
  }, [selectedSourceId]);

  const loadSourceFiles = async () => {
    try {
      setLoadingFiles(true);
      const files = await ssrApi.getSourceFiles();
      // Filter for PDF or those likely to have extractions
      const pdfFiles = files.filter(f => f.file_type === 'pdf' || f.upload_status === 'completed');
      setSourceFiles(pdfFiles);
    } catch (error) {
      console.error("Failed to load source files", error);
    } finally {
      setLoadingFiles(false);
    }
  };

  const loadExtractedTables = async (sourceId: number) => {
    if (!sourceId || isNaN(sourceId)) return;
    
    try {
      setLoadingTables(true);
      setError(null);
      const response = await ssrApi.explorer.extractedTables(sourceId);
      if (response.success) {
        // The backend returns { success: true, data: { data: [...], count: X, source_file: {...} } }
        const tableList = response.data?.data || [];
        setTables(tableList);
        if (tableList.length > 0 && !selectedTableId) {
          setSelectedTableId(tableList[0].id);
        }
      } else {
        setError(response.error || "Failed to load tables");
      }
    } catch (error: any) {
      console.error("Failed to load tables", error);
      setError(
        error?.response?.data?.error || 
        error?.response?.data?.detail || 
        "Failed to load extracted tables"
      );
    } finally {
      setLoadingTables(false);
    }
  };

  const handleSourceChange = (event: any) => {
    const id = Number(event.target.value);
    if (id) {
      setSearchParams({ sourceFile: String(id) });
    } else {
      setSearchParams({});
    }
    setSelectedTableId(null);
  };

  const selectedTable = tables.find(t => t.id === selectedTableId);
  
  const filteredTables = tables.filter(t => {
    const matchesPage = pageFilter ? t.page_number.toString() === pageFilter : true;
    const matchesType = typeFilter ? t.detected_table_type === typeFilter : true;
    return matchesPage && matchesType;
  });

  const stats = {
    totalTables: tables.length,
    totalRows: tables.reduce((sum, t) => sum + t.row_count, 0),
    pagesCovered: new Set(tables.map(t => t.page_number)).size
  };

  const renderTableContent = () => {
    if (!selectedTable) return <EmptyState title="Select a table to view" />;

    if (activeTab === 0) {
      const headers = selectedTable.headers || [];
      const rows = selectedTable.rows || [];

      if (!headers.length || !rows.length) {
        return <EmptyState title="No structured rows found" />;
      }

      const pageCol = headers.find(isPageColumn);

      return (
        <Box sx={{ overflow: "auto", height: "100%" }}>
          <Table size="small" stickyHeader>
            <TableHead>
              <TableRow>
                {headers.map((header) => (
                  <TableCell key={header} sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>
                    {header}
                  </TableCell>
                ))}
                <TableCell sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>Actions</TableCell>
              </TableRow>
            </TableHead>
            <TableBody>
              {rows.map((row, rowIndex) => {
                const targetPage = pageCol ? parsePageNumber(row[pageCol]) : null;
                const isClickable = !!targetPage;

                const handleRowClick = () => {
                  if (targetPage) {
                    navigate(`/ssr/explorer?sourceFile=${selectedSourceId}&page=${targetPage}&view=split`);
                  }
                };

                return (
                  <Tooltip 
                    key={rowIndex} 
                    title={isClickable ? "Open this section in PDF Explorer" : ""}
                    placement="top-start"
                    enterDelay={500}
                  >
                    <TableRow 
                      hover 
                      onClick={handleRowClick}
                      sx={{ 
                        cursor: isClickable ? 'pointer' : 'default',
                        '&:hover': isClickable ? { backgroundColor: alpha(theme.palette.primary.main, 0.05) } : {}
                      }}
                    >
                      {headers.map((header) => {
                        const isContent = isContentColumn(header);
                        const value = row[header] ?? "";
                        return (
                          <TableCell 
                            key={header}
                            sx={{
                              color: isContent && isClickable ? 'primary.main' : 'inherit',
                              fontWeight: isContent && isClickable ? 600 : 'inherit',
                              textDecoration: isContent && isClickable ? 'underline' : 'none',
                              textDecorationStyle: 'dotted'
                            }}
                          >
                            {value}
                          </TableCell>
                        );
                      })}
                      <TableCell>
                        {targetPage && (
                          <Button 
                            size="small" 
                            variant="text" 
                            onClick={(e) => {
                              e.stopPropagation();
                              handleRowClick();
                            }}
                            sx={{ minWidth: 0, p: 0.5 }}
                          >
                            Open P.{targetPage}
                          </Button>
                        )}
                      </TableCell>
                    </TableRow>
                  </Tooltip>
                );
              })}
            </TableBody>
          </Table>
        </Box>
      );
    }

    if (activeTab === 1) {
      return (
        <Box sx={{ p: 2, backgroundColor: '#f8fafc', borderRadius: 1, height: '100%', overflow: 'auto' }}>
          <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
            {selectedTable.raw_markdown}
          </pre>
        </Box>
      );
    }

    return (
      <Box sx={{ p: 2, backgroundColor: '#1e293b', color: '#e2e8f0', borderRadius: 1, height: '100%', overflow: 'auto' }}>
        <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
          {JSON.stringify(selectedTable.rows, null, 2)}
        </pre>
      </Box>
    );
  };

  if (loadingFiles) return <LoadingState message="Loading source files..." />;

  return (
    <WorkspaceShell
      title="Extracted Markdown Tables"
      subtitle={sourceFiles.find(f => f.id === selectedSourceId)?.file_name || "Select a source file to view extraction results"}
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
            <>
              <Button
                variant="contained"
                size="small"
                startIcon={<BuildIcon />}
                onClick={() => navigate(`/ssr/file-datasets?sourceFile=${selectedSourceId}`)}
              >
                Build File Dataset
              </Button>
              <Button
                variant="outlined"
                size="small"
                startIcon={<OpenInNewIcon />}
                onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}`)}
              >
                Open in Explorer
              </Button>
            </>
          )}
        </Stack>
      }
    >
      {!isValidSourceFileId ? (
        <EmptyState 
          title="No Source File Selected" 
          description="Please select a PDF source file from the dropdown to view its extracted markdown tables."
        />
      ) : loadingTables ? (
        <LoadingState message="Fetching extracted tables..." />
      ) : error ? (
        <Box sx={{ p: 4 }}>
          <ErrorState message={error} onRetry={() => loadExtractedTables(selectedSourceId!)} />
        </Box>
      ) : tables.length === 0 ? (
        <EmptyState 
          title="No Tables Found" 
          description="No tables were automatically extracted from this document. This usually happens if the document doesn't contain standard tabular structures or the ingestion process is still running."
        />
      ) : (
        <Box sx={{ display: 'flex', height: '100%', overflow: 'hidden' }}>
          {/* Sidebar: Table List & Filters */}
          <Box sx={{ width: 320, borderRight: '1px solid', borderColor: 'divider', display: 'flex', flexDirection: 'column' }}>
            <Box sx={{ p: 2 }}>
              <Typography variant="overline" sx={{ fontWeight: 700, color: 'text.secondary' }}>
                Quick Stats
              </Typography>
              <Grid container spacing={1} sx={{ mt: 0.5, mb: 2 }}>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.totalTables}</Typography>
                    <Typography variant="caption">Tables</Typography>
                  </Card>
                </Grid>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.totalRows}</Typography>
                    <Typography variant="caption">Rows</Typography>
                  </Card>
                </Grid>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.pagesCovered}</Typography>
                    <Typography variant="caption">Pages</Typography>
                  </Card>
                </Grid>
              </Grid>

              <Divider sx={{ my: 2 }} />

              <Stack spacing={2}>
                <TextField
                  label="Filter by Page"
                  size="small"
                  fullWidth
                  value={pageFilter}
                  onChange={(e) => setPageFilter(e.target.value)}
                  InputProps={{ startAdornment: <PageIcon sx={{ mr: 1, color: 'action.active', fontSize: 18 }} /> }}
                />
                <FormControl size="small" fullWidth>
                  <InputLabel>Table Type</InputLabel>
                  <Select
                    value={typeFilter}
                    label="Table Type"
                    onChange={(e) => setTypeFilter(e.target.value)}
                  >
                    <MenuItem value="">All Types</MenuItem>
                    <MenuItem value="ssr_items">SSR Items</MenuItem>
                    <MenuItem value="material_rates">Material Rates</MenuItem>
                    <MenuItem value="labour_rates">Labour Rates</MenuItem>
                    <MenuItem value="machinery_rates">Machinery Rates</MenuItem>
                    <MenuItem value="unknown">Unknown</MenuItem>
                  </Select>
                </FormControl>
              </Stack>
            </Box>

            <Divider />

            <List sx={{ flexGrow: 1, overflow: 'auto', p: 0 }}>
              {filteredTables.map((table) => (
                <ListItemButton
                  key={table.id}
                  selected={selectedTableId === table.id}
                  onClick={() => setSelectedTableId(table.id)}
                  sx={{
                    borderLeft: selectedTableId === table.id ? '4px solid' : '4px solid transparent',
                    borderLeftColor: 'primary.main',
                  }}
                >
                  <ListItemIcon sx={{ minWidth: 40 }}>
                    <TableIcon color={selectedTableId === table.id ? "primary" : "action"} fontSize="small" />
                  </ListItemIcon>
                  <ListItemText
                    primary={`Table ${table.table_index} (Page ${table.page_number})`}
                    secondary={
                      <Stack direction="row" spacing={1} sx={{ mt: 0.5 }}>
                        <Chip label={`${table.row_count} rows`} size="small" variant="outlined" sx={{ height: 18, fontSize: '10px' }} />
                        {table.detected_table_type && (
                          <Chip 
                            label={table.detected_table_type.replace('_', ' ')} 
                            size="small" 
                            color={table.detected_table_type === 'ssr_items' ? "success" : "default"}
                            variant="filled"
                            sx={{ height: 18, fontSize: '10px' }} 
                          />
                        )}
                      </Stack>
                    }
                    primaryTypographyProps={{ variant: 'body2', fontWeight: selectedTableId === table.id ? 700 : 400 }}
                  />
                </ListItemButton>
              ))}
            </List>
          </Box>

          {/* Main Viewer Area */}
          <Box sx={{ flexGrow: 1, display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
            {selectedTable ? (
              <>
                <Box sx={{ px: 3, py: 2, borderBottom: '1px solid', borderColor: 'divider', display: 'flex', justifyContent: 'space-between', alignItems: 'center', backgroundColor: '#fcfcfc' }}>
                  <Stack direction="row" spacing={2} alignItems="center">
                    <Typography variant="subtitle1" sx={{ fontWeight: 800 }}>
                      Table {selectedTable.table_index} — Page {selectedTable.page_number}
                    </Typography>
                    <Chip 
                      icon={<ConfidenceIcon />} 
                      label={`Confidence: ${(selectedTable.confidence * 100).toFixed(0)}%`} 
                      size="small" 
                      color={selectedTable.confidence > 0.8 ? "success" : selectedTable.confidence > 0.5 ? "warning" : "error"}
                      variant="outlined"
                    />
                    <Button
                      size="small"
                      variant="outlined"
                      startIcon={<OpenInNewIcon sx={{ fontSize: 14 }} />}
                      onClick={(e) => {
                        e.stopPropagation();
                        navigate(
                          `/ssr/explorer?fileId=${selectedSourceId}&pageId=${selectedTable.markdown_page || ""}&view=split`
                        );
                      }}
                      sx={{ ml: 1, textTransform: 'none', height: 24, fontSize: '0.75rem' }}
                    >
                      Open in Explorer (Page {selectedTable.page_number})
                    </Button>
                  </Stack>
                  <Tabs value={activeTab} onChange={(_, val) => setActiveTab(val)} sx={{ minHeight: 36 }}>
                    <Tab label="Structured Table" icon={<TableIcon sx={{ fontSize: 16 }} />} iconPosition="start" sx={{ minHeight: 36, py: 0 }} />
                    <Tab label="Raw Markdown" icon={<MarkdownIcon sx={{ fontSize: 16 }} />} iconPosition="start" sx={{ minHeight: 36, py: 0 }} />
                    <Tab label="JSON Rows" icon={<JsonIcon sx={{ fontSize: 16 }} />} iconPosition="start" sx={{ minHeight: 36, py: 0 }} />
                  </Tabs>
                </Box>
                <Box sx={{ flexGrow: 1, p: 0, overflow: 'hidden' }}>
                  {renderTableContent()}
                </Box>
              </>
            ) : (
              <EmptyState title="No table selected" description="Select a table from the sidebar to view its extracted data." />
            )}
          </Box>
        </Box>
      )}
    </WorkspaceShell>
  );
};

export default SSRExtractedTablesPage;
