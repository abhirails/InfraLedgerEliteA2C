import React, { useState, useEffect } from 'react';
import {
  Box,
  Paper,
  Typography,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TablePagination,
  CircularProgress,
  Chip
} from '@mui/material';
import { ssrApi } from '../../services/ssrApi';
import { SSRSheet, SSRSourceFile, SSRRow } from '../../types/ssr';

interface ExcelSheetViewProps {
  sheet: SSRSheet;
  sourceFile: SSRSourceFile;
}

const ExcelSheetView: React.FC<ExcelSheetViewProps> = ({ sheet, sourceFile }) => {
  const [rows, setRows] = useState<SSRRow[]>([]);
  const [loading, setLoading] = useState(false);
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(50);

  useEffect(() => {
    const loadSheetData = async () => {
      try {
        setLoading(true);
        const response = await ssrApi.explorer.sheetData(sheet.id);
        setRows(response.rows);
      } catch (error) {
        console.error('Failed to load sheet data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadSheetData();
  }, [sheet.id]);

  const handleChangePage = (event: unknown, newPage: number) => {
    setPage(newPage);
  };

  const handleChangeRowsPerPage = (event: React.ChangeEvent<HTMLInputElement>) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0);
  };

  const paginatedRows = rows.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight={400}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
        <Typography variant="h6" gutterBottom>
          {sheet.sheet_name}
        </Typography>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
          <Chip label={`Rows: ${sheet.max_row}`} size="small" />
          <Chip label={`Columns: ${sheet.max_column}`} size="small" />
          {sheet.has_merged_cells && <Chip label="Merged Cells" size="small" />}
        </Box>
      </Box>

      <TableContainer component={Paper} sx={{ maxHeight: 600 }}>
        <Table stickyHeader size="small">
          <TableHead>
            <TableRow>
              <TableCell>#</TableCell>
              {paginatedRows[0]?.cells?.map((cell: any, index: number) => (
                <TableCell key={index} sx={{ fontWeight: 'bold' }}>
                  Col {index + 1}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {paginatedRows.map((row) => (
              <TableRow key={row.id}>
                <TableCell sx={{ fontWeight: 'bold', bgcolor: 'grey.100' }}>
                  {row.row_index + 1}
                </TableCell>
                {row.cells?.map((cell: any, cellIndex: number) => (
                  <TableCell
                    key={cellIndex}
                    sx={{
                      bgcolor: cell.is_merged ? 'action.hover' : 'inherit',
                      fontStyle: cell.data_type === 'formula' ? 'italic' : 'normal'
                    }}
                  >
                    {cell.value}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <TablePagination
        rowsPerPageOptions={[10, 25, 50, 100]}
        component="div"
        count={rows.length}
        rowsPerPage={rowsPerPage}
        page={page}
        onPageChange={handleChangePage}
        onRowsPerPageChange={handleChangeRowsPerPage}
      />
    </Box>
  );
};

export default ExcelSheetView;
