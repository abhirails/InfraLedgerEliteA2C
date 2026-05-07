import React, { useMemo, useState } from "react";
import {
  Alert,
  Box,
  Button,
  Card,
  CardContent,
  Chip,
  CircularProgress,
  Divider,
  IconButton,
  InputAdornment,
  LinearProgress,
  Paper,
  Stack,
  Tab,
  Tabs,
  TextField,
  Tooltip,
  Typography,
} from "@mui/material";
import {
  AutoAwesome,
  CheckCircle,
  Code,
  Dataset,
  Description,
  PlayArrow,
  Refresh,
  Search,
  TableChart,
  Visibility,
} from "@mui/icons-material";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import {
  AITableCandidate,
  AINormalizedRow,
  getAIMarkdownDataset,
  runAIMarkdownCategorization,
  approveTableCandidate,
  promoteTableCandidate,
} from "../../api/aiMarkdownDatasetApi";

interface Props {
  sourceFileId: number;
}

type RightTab = "rows" | "markdown" | "json" | "schema";

function confidenceColor(confidence: number) {
  if (confidence >= 0.8) return "success";
  if (confidence >= 0.55) return "warning";
  return "error";
}

function formatPercent(value?: number) {
  if (value === undefined || value === null) return "0%";
  return `${Math.round(value * 100)}%`;
}

function getAllRowKeys(rows: AINormalizedRow[]) {
  const keys = new Set<string>();

  rows.forEach((row) => {
    Object.keys(row.normalized_data || {}).forEach((key) => {
      if (!key.startsWith("_")) keys.add(key);
    });
  });

  return Array.from(keys);
}

export default function AIMarkdownDatasetBuilder({ sourceFileId }: Props) {
  const queryClient = useQueryClient();

  const [selectedTableId, setSelectedTableId] = useState<number | null>(null);
  const [rightTab, setRightTab] = useState<RightTab>("rows");
  const [search, setSearch] = useState("");

  const {
    data,
    isLoading,
    isError,
    error,
    refetch,
    isFetching,
  } = useQuery({
    queryKey: ["ai-markdown-dataset", sourceFileId],
    queryFn: () => getAIMarkdownDataset(sourceFileId),
    enabled: Boolean(sourceFileId),
  });

  const runAiMutation = useMutation({
    mutationFn: () => runAIMarkdownCategorization(sourceFileId),
    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["ai-markdown-dataset", sourceFileId],
      });
    },
  });

  const approveTableMutation = useMutation({
    mutationFn: (tableId: number) => approveTableCandidate(tableId),
    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["ai-markdown-dataset", sourceFileId],
      });
    },
  });

  const promoteTableMutation = useMutation({
    mutationFn: (tableId: number) => promoteTableCandidate(tableId),
    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["ai-markdown-dataset", sourceFileId],
      });
    },
  });

  const tables = data?.tables || [];

  const selectedTable = useMemo<AITableCandidate | null>(() => {
    if (!tables.length) return null;

    if (selectedTableId) {
      return tables.find((table) => table.id === selectedTableId) || tables[0];
    }

    return tables[0];
  }, [tables, selectedTableId]);

  const selectedRows = selectedTable?.rows || [];

  const filteredRows = useMemo(() => {
    const q = search.trim().toLowerCase();

    if (!q) return selectedRows;

    return selectedRows.filter((row) => {
      const normalizedText = JSON.stringify(row.normalized_data || {}).toLowerCase();
      const rawText = (row.raw_cells || []).join(" ").toLowerCase();

      return normalizedText.includes(q) || rawText.includes(q);
    });
  }, [selectedRows, search]);

  const rowKeys = useMemo(() => getAllRowKeys(filteredRows), [filteredRows]);

  if (isLoading) {
    return (
      <Box sx={{ p: 4 }}>
        <Stack spacing={2} alignItems="center">
          <CircularProgress />
          <Typography fontWeight={700}>Loading AI Markdown dataset...</Typography>
        </Stack>
      </Box>
    );
  }

  if (isError) {
    return (
      <Box sx={{ p: 3 }}>
        <Alert severity="error">
          Failed to load AI Markdown dataset: {(error as Error)?.message}
        </Alert>
      </Box>
    );
  }

  return (
    <Box sx={{ height: "100%", display: "flex", flexDirection: "column" }}>
      {isFetching && <LinearProgress />}

      <Box
        sx={{
          px: 3,
          py: 2,
          borderBottom: "1px solid",
          borderColor: "divider",
          bgcolor: "background.paper",
        }}
      >
        <Stack
          direction={{ xs: "column", md: "row" }}
          alignItems={{ xs: "stretch", md: "center" }}
          justifyContent="space-between"
          spacing={2}
        >
          <Box>
            <Stack direction="row" spacing={1.2} alignItems="center">
              <AutoAwesome color="primary" />
              <Typography variant="h5" fontWeight={900}>
                AI Markdown Dataset Builder
              </Typography>
            </Stack>

            <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5 }}>
              Source File: <b>{data?.source_file_name}</b>
            </Typography>
          </Box>

          <Stack direction="row" spacing={1}>
            <Button
              variant="outlined"
              startIcon={<Refresh />}
              onClick={() => refetch()}
            >
              Refresh
            </Button>

            <Button
              variant="contained"
              startIcon={
                runAiMutation.isPending ? (
                  <CircularProgress size={18} color="inherit" />
                ) : (
                  <PlayArrow />
                )
              }
              disabled={runAiMutation.isPending}
              onClick={() => runAiMutation.mutate()}
            >
              Run AI Categorization
            </Button>
          </Stack>
        </Stack>
      </Box>

      <Box sx={{ p: 2, bgcolor: "#f6f8fb" }}>
        <Stack direction={{ xs: "column", md: "row" }} spacing={2}>
          <SummaryCard
            icon={<Description />}
            label="Markdown Pages"
            value={data?.summary.pages_count || 0}
          />
          <SummaryCard
            icon={<TableChart />}
            label="AI Tables"
            value={data?.summary.tables_count || 0}
          />
          <SummaryCard
            icon={<Dataset />}
            label="Normalized Rows"
            value={data?.summary.rows_count || 0}
          />
          <SummaryCard
            icon={<CheckCircle />}
            label="Approved Rows"
            value={data?.summary.approved_rows_count || 0}
          />
        </Stack>
      </Box>

      <Box sx={{ flex: 1, display: "grid", gridTemplateColumns: "360px 1fr", minHeight: 0 }}>
        <Box
          sx={{
            borderRight: "1px solid",
            borderColor: "divider",
            overflow: "auto",
            bgcolor: "background.paper",
          }}
        >
          <Box sx={{ p: 2 }}>
            <Typography variant="overline" color="text.secondary" fontWeight={900}>
              AI Table Groups
            </Typography>

            <Stack spacing={1.2} sx={{ mt: 1 }}>
              {tables.length === 0 && (
                <Alert severity="info">
                  No AI categorized tables yet. Click <b>Run AI Categorization</b>.
                </Alert>
              )}

              {tables.map((table) => (
                <TableGroupCard
                  key={table.id}
                  table={table}
                  selected={selectedTable?.id === table.id}
                  onClick={() => {
                    setSelectedTableId(table.id);
                    setRightTab("rows");
                  }}
                />
              ))}
            </Stack>
          </Box>
        </Box>

        <Box sx={{ minWidth: 0, minHeight: 0, display: "flex", flexDirection: "column" }}>
          {!selectedTable ? (
            <Box sx={{ p: 4 }}>
              <Alert severity="info">
                Select a table group or run AI categorization.
              </Alert>
            </Box>
          ) : (
            <>
              <Box
                sx={{
                  px: 3,
                  py: 2,
                  borderBottom: "1px solid",
                  borderColor: "divider",
                  bgcolor: "background.paper",
                }}
              >
                <Stack
                  direction={{ xs: "column", lg: "row" }}
                  justifyContent="space-between"
                  spacing={2}
                >
                  <Box>
                    <Stack direction="row" spacing={1} alignItems="center">
                      <Typography variant="h6" fontWeight={900}>
                        {selectedTable.title || selectedTable.category || "Untitled Table"}
                      </Typography>

                      <Chip
                        size="small"
                        label={selectedTable.category || "uncategorized"}
                        color="primary"
                        variant="outlined"
                      />

                      <Chip
                        size="small"
                        label={formatPercent(selectedTable.confidence)}
                        color={confidenceColor(selectedTable.confidence) as any}
                      />
                    </Stack>

                    <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5 }}>
                      Page {selectedTable.page_number || "-"} ·{" "}
                      {selectedTable.rows?.length || selectedTable.rows_count || 0} rows ·{" "}
                      {selectedTable.detected_columns?.length || 0} columns
                    </Typography>
                  </Box>

                  <Stack direction="row" spacing={1}>
                    <Button
                      variant="outlined"
                      startIcon={<CheckCircle />}
                      onClick={() => approveTableMutation.mutate(selectedTable.id)}
                      disabled={approveTableMutation.isPending}
                    >
                      Approve Table
                    </Button>

                    <Button
                      variant="contained"
                      color="success"
                      startIcon={<Dataset />}
                      onClick={() => promoteTableMutation.mutate(selectedTable.id)}
                      disabled={promoteTableMutation.isPending}
                    >
                      Promote to SSR Items
                    </Button>
                  </Stack>
                </Stack>
              </Box>

              <Box
                sx={{
                  px: 3,
                  borderBottom: "1px solid",
                  borderColor: "divider",
                  bgcolor: "background.paper",
                }}
              >
                <Tabs
                  value={rightTab}
                  onChange={(_, value) => setRightTab(value)}
                >
                  <Tab value="rows" label="Normalized Rows" icon={<TableChart />} iconPosition="start" />
                  <Tab value="markdown" label="Raw Markdown" icon={<Description />} iconPosition="start" />
                  <Tab value="schema" label="Schema" icon={<Visibility />} iconPosition="start" />
                  <Tab value="json" label="Raw JSON" icon={<Code />} iconPosition="start" />
                </Tabs>
              </Box>

              <Box sx={{ flex: 1, overflow: "hidden", bgcolor: "#f8fafc" }}>
                {rightTab === "rows" && (
                  <RowsPanel
                    rows={filteredRows}
                    rowKeys={rowKeys}
                    search={search}
                    onSearchChange={setSearch}
                  />
                )}

                {rightTab === "markdown" && (
                  <MarkdownPanel markdown={selectedTable.raw_markdown_block || ""} />
                )}

                {rightTab === "schema" && (
                  <SchemaPanel columns={selectedTable.detected_columns || []} />
                )}

                {rightTab === "json" && (
                  <JsonPanel value={selectedTable} />
                )}
              </Box>
            </>
          )}
        </Box>
      </Box>
    </Box>
  );
}

function SummaryCard({
  icon,
  label,
  value,
}: {
  icon: React.ReactNode;
  label: string;
  value: number;
}) {
  return (
    <Card sx={{ flex: 1, borderRadius: 3, boxShadow: "0 8px 24px rgba(15, 23, 42, 0.08)" }}>
      <CardContent>
        <Stack direction="row" spacing={1.5} alignItems="center">
          <Box
            sx={{
              width: 42,
              height: 42,
              borderRadius: 2,
              display: "grid",
              placeItems: "center",
              bgcolor: "primary.main",
              color: "primary.contrastText",
            }}
          >
            {icon}
          </Box>
          <Box>
            <Typography variant="h5" fontWeight={900}>
              {value}
            </Typography>
            <Typography variant="body2" color="text.secondary">
              {label}
            </Typography>
          </Box>
        </Stack>
      </CardContent>
    </Card>
  );
}

function TableGroupCard({
  table,
  selected,
  onClick,
}: {
  table: AITableCandidate;
  selected: boolean;
  onClick: () => void;
}) {
  return (
    <Paper
      onClick={onClick}
      elevation={0}
      sx={{
        p: 1.6,
        cursor: "pointer",
        borderRadius: 2.5,
        border: "1px solid",
        borderColor: selected ? "primary.main" : "divider",
        bgcolor: selected ? "primary.50" : "background.paper",
        boxShadow: selected ? "0 8px 22px rgba(37, 99, 235, 0.14)" : "none",
        "&:hover": {
          borderColor: "primary.main",
          bgcolor: "#eff6ff",
        },
      }}
    >
      <Stack direction="row" spacing={1.2} alignItems="flex-start">
        <TableChart color={selected ? "primary" : "disabled"} />

        <Box sx={{ minWidth: 0, flex: 1 }}>
          <Typography fontWeight={900} noWrap>
            {table.title || table.category || "Untitled Table"}
          </Typography>

          <Typography variant="body2" color="text.secondary" noWrap>
            {table.category || "uncategorized"}
          </Typography>

          <Stack direction="row" spacing={0.7} sx={{ mt: 1 }} flexWrap="wrap">
            <Chip
              size="small"
              label={`${table.rows_count || table.rows?.length || 0} rows`}
            />
            <Chip
              size="small"
              label={formatPercent(table.confidence)}
              color={confidenceColor(table.confidence) as any}
            />
          </Stack>
        </Box>
      </Stack>
    </Paper>
  );
}

function RowsPanel({
  rows,
  rowKeys,
  search,
  onSearchChange,
}: {
  rows: AINormalizedRow[];
  rowKeys: string[];
  search: string;
  onSearchChange: (value: string) => void;
}) {
  return (
    <Box sx={{ height: "100%", display: "flex", flexDirection: "column", p: 2 }}>
      <TextField
        size="small"
        value={search}
        onChange={(event) => onSearchChange(event.target.value)}
        placeholder="Search normalized rows or raw cells..."
        sx={{ mb: 2, bgcolor: "background.paper" }}
        InputProps={{
          startAdornment: (
            <InputAdornment position="start">
              <Search />
            </InputAdornment>
          ),
        }}
      />

      <Paper
        elevation={0}
        sx={{
          flex: 1,
          overflow: "auto",
          border: "1px solid",
          borderColor: "divider",
          borderRadius: 3,
        }}
      >
        <Box component="table" sx={{ width: "100%", borderCollapse: "collapse", minWidth: 900 }}>
          <Box component="thead" sx={{ position: "sticky", top: 0, zIndex: 2, bgcolor: "#f1f5f9" }}>
            <Box component="tr">
              <HeaderCell>#</HeaderCell>
              <HeaderCell>Page</HeaderCell>
              {rowKeys.map((key) => (
                <HeaderCell key={key}>{key.replace(/_/g, " ").toUpperCase()}</HeaderCell>
              ))}
              <HeaderCell>Confidence</HeaderCell>
              <HeaderCell>Raw Cells</HeaderCell>
            </Box>
          </Box>

          <Box component="tbody">
            {rows.length === 0 && (
              <Box component="tr">
                <BodyCell colSpan={rowKeys.length + 4}>
                  <Alert severity="info">No rows found.</Alert>
                </BodyCell>
              </Box>
            )}

            {rows.map((row, index) => (
              <Box component="tr" key={row.id || index} sx={{ "&:hover": { bgcolor: "#f8fafc" } }}>
                <BodyCell>{index + 1}</BodyCell>
                <BodyCell>P.{row.page_number}</BodyCell>

                {rowKeys.map((key) => (
                  <BodyCell key={key}>
                    {row.normalized_data?.[key] !== undefined &&
                    row.normalized_data?.[key] !== null &&
                    row.normalized_data?.[key] !== ""
                      ? String(row.normalized_data[key])
                      : "-"}
                  </BodyCell>
                ))}

                <BodyCell>
                  <Chip
                    size="small"
                    label={formatPercent(row.confidence)}
                    color={confidenceColor(row.confidence) as any}
                  />
                </BodyCell>

                <BodyCell>
                  <Tooltip title={(row.raw_cells || []).join(" | ")}>
                    <IconButton size="small">
                      <Visibility fontSize="small" />
                    </IconButton>
                  </Tooltip>
                  {(row.raw_cells || []).slice(0, 4).join(" | ")}
                </BodyCell>
              </Box>
            ))}
          </Box>
        </Box>
      </Paper>
    </Box>
  );
}

function HeaderCell({ children }: { children: React.ReactNode }) {
  return (
    <Box
      component="th"
      sx={{
        textAlign: "left",
        p: 1.4,
        fontSize: 12,
        fontWeight: 900,
        color: "text.secondary",
        borderBottom: "1px solid",
        borderColor: "divider",
        whiteSpace: "nowrap",
      }}
    >
      {children}
    </Box>
  );
}

function BodyCell({
  children,
  colSpan,
}: {
  children: React.ReactNode;
  colSpan?: number;
}) {
  return (
    <Box
      component="td"
      colSpan={colSpan}
      sx={{
        p: 1.4,
        borderBottom: "1px solid",
        borderColor: "divider",
        verticalAlign: "top",
        fontSize: 14,
        whiteSpace: "nowrap",
      }}
    >
      {children}
    </Box>
  );
}

function MarkdownPanel({ markdown }: { markdown: string }) {
  return (
    <Box sx={{ height: "100%", p: 2 }}>
      <Paper
        elevation={0}
        sx={{
          height: "100%",
          overflow: "auto",
          p: 2,
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          bgcolor: "#0f172a",
          color: "#e5e7eb",
          fontFamily: "monospace",
          fontSize: 13,
          whiteSpace: "pre-wrap",
        }}
      >
        {markdown || "No markdown block available for this table."}
      </Paper>
    </Box>
  );
}

function JsonPanel({ value }: { value: any }) {
  return (
    <Box sx={{ height: "100%", p: 2 }}>
      <Paper
        elevation={0}
        sx={{
          height: "100%",
          overflow: "auto",
          p: 2,
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          bgcolor: "#020617",
          color: "#d1d5db",
          fontFamily: "monospace",
          fontSize: 13,
          whiteSpace: "pre-wrap",
        }}
      >
        {JSON.stringify(value, null, 2)}
      </Paper>
    </Box>
  );
}

function SchemaPanel({ columns }: { columns: any[] }) {
  return (
    <Box sx={{ height: "100%", p: 2 }}>
      <Paper
        elevation={0}
        sx={{
          height: "100%",
          overflow: "auto",
          borderRadius: 3,
          border: "1px solid",
          borderColor: "divider",
          bgcolor: "background.paper",
        }}
      >
        <Box component="table" sx={{ width: "100%", borderCollapse: "collapse" }}>
          <Box component="thead" sx={{ bgcolor: "#f1f5f9" }}>
            <Box component="tr">
              <HeaderCell>Name</HeaderCell>
              <HeaderCell>Label</HeaderCell>
              <HeaderCell>Type</HeaderCell>
              <HeaderCell>Source</HeaderCell>
            </Box>
          </Box>

          <Box component="tbody">
            {columns.length === 0 && (
              <Box component="tr">
                <BodyCell colSpan={4}>No schema detected.</BodyCell>
              </Box>
            )}

            {columns.map((column, index) => (
              <Box component="tr" key={`${column.name}-${index}`}>
                <BodyCell>{column.name || "-"}</BodyCell>
                <BodyCell>{column.label || "-"}</BodyCell>
                <BodyCell>{column.type || "-"}</BodyCell>
                <BodyCell>
                  <Chip
                    size="small"
                    label={column.source || "unknown"}
                    variant="outlined"
                  />
                </BodyCell>
              </Box>
            ))}
          </Box>
        </Box>
      </Paper>
    </Box>
  );
}
