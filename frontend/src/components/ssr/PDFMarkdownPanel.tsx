import React from 'react';
import { Box, Typography, Divider, alpha, useTheme } from '@mui/material';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFMarkdownPanelProps {
  page: SSRMarkdownPage | null;
  loading?: boolean;
}

const PDFMarkdownPanel: React.FC<PDFMarkdownPanelProps> = ({ page, loading = false }) => {
  const theme = useTheme();

  if (loading) {
    return (
      <Box sx={{ p: 4, textAlign: 'center' }}>
        <Typography color="text.secondary">Loading markdown content...</Typography>
      </Box>
    );
  }

  if (!page) {
    return (
      <Box sx={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <Typography color="text.secondary">Select a page to view markdown</Typography>
      </Box>
    );
  }

  return (
    <Box sx={{ p: { xs: 2, md: 4 }, height: '100%', overflow: 'auto', backgroundColor: 'background.paper' }}>
      <Box sx={{ maxWidth: 900, mx: 'auto' }}>
        <Box sx={{ mb: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Typography variant="h5" sx={{ fontWeight: 800, color: 'text.primary' }}>
            Page {page.page_number} Reconstructed
          </Typography>
          <Typography variant="caption" color="text.secondary">
            Last updated: {new Date(page.updated_at).toLocaleString()}
          </Typography>
        </Box>
        
        <Divider sx={{ mb: 4 }} />

        <Box className="markdown-body">
          <ReactMarkdown remarkPlugins={[remarkGfm]}>
            {page.markdown_content || '_No markdown content available for this page._'}
          </ReactMarkdown>
        </Box>
        
        <Box sx={{ mt: 8, pt: 4, borderTop: '1px solid', borderColor: 'divider', textAlign: 'center' }}>
          <Typography variant="caption" color="text.secondary">
            --- End of Page {page.page_number} ---
          </Typography>
        </Box>
      </Box>
    </Box>
  );
};

export default PDFMarkdownPanel;
