import React, { useMemo, useRef } from 'react';
import { 
  Box, 
  Table, 
  TableBody, 
  TableCell, 
  TableContainer, 
  TableHead, 
  TableRow, 
  Paper, 
  Tabs, 
  Tab, 
  Typography,
  Stack,
  alpha,
  useTheme
} from '@mui/material';
import { 
  useReactTable, 
  getCoreRowModel, 
  flexRender,
  createColumnHelper
} from '@tanstack/react-table';
import { useVirtualizer } from '@tanstack/react-virtual';
import { SSRSheet, ExplorerRowData } from '../../types/ssr';

interface ExcelWorkspaceProps {
  sheets: SSRSheet[];
  selectedSheetIndex: number;
  onSheetChange: (index: number) => void;
  rows: ExplorerRowData[];
  density: 'compact' | 'standard';
  loading?: boolean;
}

const ROW_TYPE_STYLES: Record<string, { bg: string; fontWeight: number; color: string }> = {
  title: { bg: '#eff6ff', fontWeight: 800, color: '#1e40af' },
  header: { bg: '#f8fafc', fontWeight: 700, color: '#475569' },
  subheader: { bg: '#f1f5f9', fontWeight: 600, color: '#475569' },
  data: { bg: '#ffffff', fontWeight: 400, color: '#1e293b' },
  footer: { bg: '#f8fafc', fontWeight: 700, color: '#1e293b' },
  empty: { bg: '#ffffff', fontWeight: 400, color: '#94a3b8' },
  other: { bg: '#ffffff', fontWeight: 400, color: '#1e293b' },
};

function excelColumnName(index: number): string {
  let name = '';
  let n = index + 1;

  while (n > 0) {
    const rem = (n - 1) % 26;
    name = String.fromCharCode(65 + rem) + name;
    n = Math.floor((n - 1) / 26);
  }

  return name;
}

const ExcelWorkspace: React.FC<ExcelWorkspaceProps> = ({
  sheets,
  selectedSheetIndex,
  onSheetChange,
  rows,
  density,
  loading = false,
}) => {
  const theme = useTheme();
  const parentRef = useRef<HTMLDivElement>(null);

  const selectedSheet = sheets[selectedSheetIndex];
  
  // Find max columns to define table structure
  const maxCols = useMemo(() => {
    let max = 0;
    rows.forEach(row => {
      row.cells.forEach(cell => {
        if (cell.col > max) max = cell.col;
      });
    });
    return max + 1;
  }, [rows]);

  const columns = useMemo(() => {
    const cols = [];
    // Row Index column (Sticky)
    cols.push({
      id: 'row_index',
      header: '#',
      accessorKey: 'row_index',
      size: 50,
    });

    for (let i = 0; i < maxCols; i++) {
      cols.push({
        id: `col_${i}`,
        header: excelColumnName(i),
        accessorFn: (row: ExplorerRowData) => {
          const cell = row.cells.find(c => c.col === i);
          return cell ? cell.value : '';
        },
        size: 150,
      });
    }
    return cols;
  }, [maxCols]);

  const table = useReactTable({
    data: rows,
    columns,
    getCoreRowModel: getCoreRowModel(),
  });

  const { rows: tableRows } = table.getRowModel();

  const rowVirtualizer = useVirtualizer({
    count: tableRows.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => (density === 'compact' ? 32 : 44),
    overscan: 10,
  });

  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%', overflow: 'hidden' }}>
      {/* Sheet Tabs */}
      <Box sx={{ borderBottom: 1, borderColor: 'divider', backgroundColor: 'background.paper' }}>
        <Tabs
          value={selectedSheetIndex}
          onChange={(_, val) => onSheetChange(val)}
          variant="scrollable"
          scrollButtons="auto"
          sx={{ minHeight: 40 }}
        >
          {sheets.map((sheet, idx) => (
            <Tab 
              key={sheet.id} 
              label={
                <Stack direction="row" spacing={1} alignItems="center">
                  <Typography variant="caption" sx={{ fontWeight: 700 }}>{sheet.sheet_name}</Typography>
                  {sheet.data_rows && (
                    <Typography variant="caption" color="text.secondary" sx={{ fontSize: '10px' }}>
                      [{sheet.data_rows.length} rows]
                    </Typography>
                  )}
                </Stack>
              }
              sx={{ py: 1, minHeight: 40 }}
            />
          ))}
        </Tabs>
      </Box>

      {/* Virtualized Table Container */}
      <Box 
        ref={parentRef}
        sx={{ 
          flexGrow: 1, 
          overflow: 'auto', 
          backgroundColor: '#f1f5f9',
          position: 'relative'
        }}
      >
        <Table 
          stickyHeader 
          sx={{ 
            borderCollapse: 'separate', 
            borderSpacing: 0,
            tableLayout: 'fixed',
            width: 'fit-content',
            minWidth: '100%'
          }}
        >
          <TableHead>
            {table.getHeaderGroups().map(headerGroup => (
              <TableRow key={headerGroup.id}>
                {headerGroup.headers.map((header, idx) => (
                  <TableCell
                    key={header.id}
                    sx={{
                      width: header.column.getSize(),
                      backgroundColor: '#f8fafc',
                      color: '#64748b',
                      fontSize: '11px',
                      fontWeight: 800,
                      borderRight: '1px solid #e2e8f0',
                      borderBottom: '2px solid #cbd5e1',
                      textAlign: 'center',
                      position: idx === 0 ? 'sticky' : 'relative',
                      left: idx === 0 ? 0 : 'auto',
                      zIndex: idx === 0 ? 11 : 1,
                      p: 0.5
                    }}
                  >
                    {flexRender(header.column.columnDef.header, header.getContext())}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableHead>
          <TableBody sx={{ position: 'relative', height: `${rowVirtualizer.getTotalSize()}px` }}>
            {rowVirtualizer.getVirtualItems().map(virtualRow => {
              const row = tableRows[virtualRow.index];
              const rowData = row.original as ExplorerRowData;
              const style = ROW_TYPE_STYLES[rowData.row_type] || ROW_TYPE_STYLES.data;

              return (
                <TableRow
                  key={virtualRow.key}
                  data-index={virtualRow.index}
                  ref={rowVirtualizer.measureElement}
                  sx={{
                    position: 'absolute',
                    top: 0,
                    transform: `translateY(${virtualRow.start}px)`,
                    width: '100%',
                    display: 'flex',
                    backgroundColor: style.bg,
                    '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.05) }
                  }}
                >
                  {row.getVisibleCells().map((cell, idx) => (
                    <TableCell
                      key={cell.id}
                      sx={{
                        width: cell.column.getSize(),
                        fontSize: density === 'compact' ? '0.75rem' : '0.8125rem',
                        fontWeight: style.fontWeight,
                        color: style.color,
                        borderRight: '1px solid #e2e8f0',
                        borderBottom: '1px solid #e2e8f0',
                        whiteSpace: 'nowrap',
                        overflow: 'hidden',
                        textOverflow: 'ellipsis',
                        py: density === 'compact' ? 0.5 : 1,
                        px: 1.5,
                        position: idx === 0 ? 'sticky' : 'relative',
                        left: idx === 0 ? 0 : 'auto',
                        zIndex: idx === 0 ? 10 : 1,
                        backgroundColor: 'inherit'
                      }}
                    >
                      {flexRender(cell.column.columnDef.cell, cell.getContext())}
                    </TableCell>
                  ))}
                </TableRow>
              );
            })}
          </TableBody>
        </Table>

        {loading && rows.length === 0 && (
           <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%' }}>
             <Typography color="text.secondary">Loading sheet data...</Typography>
           </Box>
        )}

        {!loading && rows.length === 0 && (
          <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%' }}>
            <Typography color="text.secondary">No data available in this sheet.</Typography>
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default ExcelWorkspace;
