import React from 'react';
import { Box, Typography, alpha } from '@mui/material';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFOriginalPanelProps {
  page: SSRMarkdownPage | null;
  loading?: boolean;
}

const PDFOriginalPanel: React.FC<PDFOriginalPanelProps> = ({ page, loading = false }) => {
  if (loading) {
    return (
      <Box sx={{ p: 4, textAlign: 'center' }}>
        <Typography color="text.secondary">Loading original preview...</Typography>
      </Box>
    );
  }

  if (!page) {
    return (
      <Box sx={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <Typography color="text.secondary">Select a page to view original</Typography>
      </Box>
    );
  }

  return (
    <Box 
      sx={{ 
        height: '100%', 
        backgroundColor: '#525659', // Standard PDF viewer background
        display: 'flex', 
        flexDirection: 'column',
        overflow: 'auto',
        p: 2
      }}
    >
      <Box 
        sx={{ 
          maxWidth: '100%', 
          width: 'fit-content', 
          mx: 'auto', 
          backgroundColor: 'white',
          boxShadow: '0 4px 12px rgba(0,0,0,0.3)',
          minHeight: '800px',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          p: 1
        }}
      >
        {page.page_image ? (
          <img 
            src={page.page_image} 
            alt={`Page ${page.page_number} original`}
            loading="lazy"
            style={{ maxWidth: '100%', height: 'auto', display: 'block' }}
          />
        ) : (
          <Box sx={{ p: 4, textAlign: 'center' }}>
            <Typography variant="h6" color="text.secondary" gutterBottom>
              Page {page.page_number} Original
            </Typography>
            <Typography variant="body2" color="text.disabled">
              Original page preview not available for this document.
            </Typography>
            <Box 
              sx={{ 
                mt: 4, 
                width: 200, 
                height: 300, 
                border: '2px dashed', 
                borderColor: 'divider', 
                mx: 'auto',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center'
              }}
            >
              <Typography variant="caption" color="text.disabled">PDF SNAPSHOT</Typography>
            </Box>
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default PDFOriginalPanel;
