import React, { useState } from 'react';
import { Box, IconButton, Tooltip, Divider, alpha, useTheme } from '@mui/material';
import { 
  ChevronLeft as ChevronLeftIcon, 
  ChevronRight as ChevronRightIcon 
} from '@mui/icons-material';
import PDFPageNavigator from './PDFPageNavigator';
import PDFMarkdownPanel from './PDFMarkdownPanel';
import PDFOriginalPanel from './PDFOriginalPanel';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFWorkspaceProps {
  pages: any[];
  selectedPageId: number | null;
  selectedPageData: SSRMarkdownPage | null;
  onPageSelect: (id: number) => void;
  viewMode: 'split' | 'original' | 'markdown';
  initialPage?: number;
  initialView?: 'split' | 'original' | 'markdown';
  loading?: boolean;
  pageLoading?: boolean;
}

const PDFWorkspace: React.FC<PDFWorkspaceProps> = ({
  pages,
  selectedPageId,
  selectedPageData,
  onPageSelect,
  viewMode,
  loading = false,
  pageLoading = false,
}) => {
  const theme = useTheme();
  const [navCollapsed, setNavCollapsed] = useState(false);

  return (
    <Box sx={{ display: 'flex', height: '100%', overflow: 'hidden' }}>
      {/* Page Navigator */}
      <Box 
        sx={{ 
          width: navCollapsed ? 0 : 240, 
          height: '100%',
          transition: theme.transitions.create('width'),
          overflow: 'hidden',
          position: 'relative'
        }}
      >
        <PDFPageNavigator 
          pages={pages} 
          selectedPageId={selectedPageId} 
          onPageSelect={onPageSelect} 
          loading={loading}
        />
        <IconButton
          size="small"
          onClick={() => setNavCollapsed(!navCollapsed)}
          sx={{
            position: 'absolute',
            right: -12,
            top: '50%',
            transform: 'translateY(-50%)',
            zIndex: 10,
            backgroundColor: 'background.paper',
            border: '1px solid',
            borderColor: 'divider',
            '&:hover': { backgroundColor: '#f1f5f9' }
          }}
        >
          {navCollapsed ? <ChevronRightIcon fontSize="small" /> : <ChevronLeftIcon fontSize="small" />}
        </IconButton>
      </Box>

      {/* Main Panel(s) */}
      <Box sx={{ flexGrow: 1, display: 'flex', height: '100%', overflow: 'hidden' }}>
        {(viewMode === 'split' || viewMode === 'original') && (
          <Box sx={{ flexGrow: viewMode === 'split' ? 1 : 2, height: '100%', borderRight: viewMode === 'split' ? '1px solid' : 'none', borderColor: 'divider' }}>
            <PDFOriginalPanel page={selectedPageData} loading={pageLoading} />
          </Box>
        )}
        
        {(viewMode === 'split' || viewMode === 'markdown') && (
          <Box sx={{ flexGrow: viewMode === 'split' ? 1 : 2, height: '100%' }}>
            <PDFMarkdownPanel page={selectedPageData} loading={pageLoading} />
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default PDFWorkspace;
