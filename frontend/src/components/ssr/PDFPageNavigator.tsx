import React, { useRef } from 'react';
import { 
  Box, 
  List, 
  ListItemButton, 
  ListItemText, 
  Typography, 
  Chip, 
  Tooltip,
  alpha, 
  useTheme 
} from '@mui/material';
import { useVirtualizer } from '@tanstack/react-virtual';
import { TableChartOutlined as TableIcon } from '@mui/icons-material';

interface PDFPageNavigatorProps {
  pages: any[];
  selectedPageId: number | null;
  onPageSelect: (id: number) => void;
  loading?: boolean;
}

const PDFPageNavigator: React.FC<PDFPageNavigatorProps> = ({
  pages,
  selectedPageId,
  onPageSelect,
  loading = false,
}) => {
  const theme = useTheme();
  const parentRef = useRef<HTMLDivElement>(null);

  const rowVirtualizer = useVirtualizer({
    count: pages.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 48,
    overscan: 5,
  });

  return (
    <Box 
      ref={parentRef}
      sx={{ 
        height: '100%', 
        overflow: 'auto', 
        borderRight: '1px solid', 
        borderColor: 'divider',
        backgroundColor: 'background.paper'
      }}
    >
      <Box
        sx={{
          height: `${rowVirtualizer.getTotalSize()}px`,
          width: '100%',
          position: 'relative',
        }}
      >
        {rowVirtualizer.getVirtualItems().map((virtualRow) => {
          const page = pages[virtualRow.index];
          const isSelected = selectedPageId === page.id;

          return (
            <Box
              key={virtualRow.key}
              sx={{
                position: 'absolute',
                top: 0,
                left: 0,
                width: '100%',
                height: `${virtualRow.size}px`,
                transform: `translateY(${virtualRow.start}px)`,
              }}
            >
              <ListItemButton
                selected={isSelected}
                onClick={() => onPageSelect(page.id)}
                sx={{
                  height: '100%',
                  px: 2,
                  py: 1,
                  borderBottom: '1px solid',
                  borderColor: alpha(theme.palette.divider, 0.5),
                  '&.Mui-selected': {
                    backgroundColor: alpha(theme.palette.primary.main, 0.1),
                    borderLeft: `4px solid ${theme.palette.primary.main}`,
                    '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.15) },
                  },
                }}
              >
                <ListItemText
                  primary={
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <Typography variant="body2" sx={{ fontWeight: isSelected ? 800 : 500 }}>
                        Page {page.page_number}
                      </Typography>
                      {page.has_table && (
                        <Tooltip title="Contains Tables">
                          <TableIcon sx={{ fontSize: 14, color: 'primary.main' }} />
                        </Tooltip>
                      )}
                    </Box>
                  }
                  secondary={
                    page.ocr_confidence && (
                      <Typography variant="caption" color="text.secondary">
                        OCR: {(page.ocr_confidence * 100).toFixed(0)}%
                      </Typography>
                    )
                  }
                />
              </ListItemButton>
            </Box>
          );
        })}
      </Box>
      {pages.length === 0 && !loading && (
        <Box sx={{ p: 3, textAlign: 'center' }}>
          <Typography variant="body2" color="text.secondary">No pages found.</Typography>
        </Box>
      )}
    </Box>
  );
};

export default PDFPageNavigator;
