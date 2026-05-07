import React, { useState } from 'react';
import {
  Box,
  Paper,
  Typography,
  Tabs,
  Tab,
  Chip,
  Divider
} from '@mui/material';
import ReactMarkdown from 'react-markdown';
import { SSRMarkdownPage, SSRSourceFile } from '../../types/ssr';

interface PDFPageViewProps {
  page: SSRMarkdownPage;
  sourceFile: SSRSourceFile;
}

const PDFPageView: React.FC<PDFPageViewProps> = ({ page, sourceFile }) => {
  const [activeTab, setActiveTab] = useState(0);

  return (
    <Box>
      <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
        <Typography variant="h6" gutterBottom>
          Page {page.page_number}
        </Typography>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 1 }}>
          <Chip label={`OCR Confidence: ${(page.ocr_confidence * 100).toFixed(1)}%`} size="small" />
          {page.has_table && <Chip label="Contains Tables" size="small" />}
          {page.is_continuation && <Chip label="Continuation" size="small" />}
        </Box>
      </Box>

      <Tabs value={activeTab} onChange={(_, newValue) => setActiveTab(newValue)} sx={{ mb: 2 }}>
        <Tab label="Markdown View" />
        <Tab label="Raw Text" />
        <Tab label="Tables" />
      </Tabs>

      <Paper sx={{ p: 3, maxHeight: 600, overflow: 'auto' }}>
        {activeTab === 0 && (
          <Box sx={{ fontFamily: 'monospace', fontSize: '0.9rem' }}>
            <ReactMarkdown>{page.markdown_content}</ReactMarkdown>
          </Box>
        )}

        {activeTab === 1 && (
          <Box sx={{ whiteSpace: 'pre-wrap', fontFamily: 'monospace', fontSize: '0.9rem' }}>
            {page.text_content}
          </Box>
        )}

        {activeTab === 2 && page.table_data && page.table_data.length > 0 && (
          <Box>
            <Typography variant="subtitle1" gutterBottom>
              Extracted Tables ({page.table_data.length})
            </Typography>
            {page.table_data.map((table: any, index: number) => (
              <Box key={index} sx={{ mb: 3 }}>
                <Typography variant="subtitle2" gutterBottom>
                  Table {index + 1}
                </Typography>
                <Box
                  component="pre"
                  sx={{
                    p: 1,
                    bgcolor: 'grey.100',
                    borderRadius: 1,
                    overflow: 'auto',
                    fontSize: '0.8rem'
                  }}
                >
                  {JSON.stringify(table, null, 2)}
                </Box>
                <Divider sx={{ my: 2 }} />
              </Box>
            ))}
          </Box>
        )}
      </Paper>
    </Box>
  );
};

export default PDFPageView;
