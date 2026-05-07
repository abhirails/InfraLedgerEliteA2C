import React, { useState, useEffect, useCallback } from 'react';
import {
  Box,
  Tabs,
  Tab,
  Paper,
  Typography,
  CircularProgress,
  Alert,
  Grid,
  TextField,
  IconButton
} from '@mui/material';
import {
  Search as SearchIcon,
  Refresh as RefreshIcon
} from '@mui/icons-material';
import { ssrApi } from '../../services/ssrApi';
import { SSRSourceFile, SSRSheet, SSRMarkdownPage } from '../../types/ssr';
import SourceFileList from './SourceFileList';
import ExcelSheetView from './ExcelSheetView';
import PDFPageView from './PDFPageView';
import SearchResults from './SearchResults';

const SSRExplorer: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [selectedFile, setSelectedFile] = useState<SSRSourceFile | null>(null);
  const [selectedSheet, setSelectedSheet] = useState<SSRSheet | null>(null);
  const [selectedPage, setSelectedPage] = useState<SSRMarkdownPage | null>(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadSourceFiles = useCallback(async () => {
    try {
      setLoading(true);
      const response = await ssrApi.explorer.sourceFiles();
      setSourceFiles(response.data);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Failed to load source files');
    } finally {
      setLoading(false);
    }
  }, []);

  const handleSearch = async () => {
    if (!searchQuery.trim()) return;

    try {
      setLoading(true);
      const params: any = { q: searchQuery };
      if (selectedFile) params.source_file_id = selectedFile.id;
      if (selectedSheet) params.sheet_id = selectedSheet.id;
      if (selectedPage) params.page_id = selectedPage.id;

      const response = await ssrApi.explorer.search(params);
      setSearchResults(response.results);
      setActiveTab(1);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Search failed');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadSourceFiles();
  }, [loadSourceFiles]);

  const handleFileSelect = (file: SSRSourceFile) => {
    setSelectedFile(file);
    setSelectedSheet(null);
    setSelectedPage(null);
    setSearchResults(null);
  };

  const handleSheetSelect = (sheet: SSRSheet) => {
    setSelectedSheet(sheet);
    setSelectedPage(null);
  };

  const handlePageSelect = (page: SSRMarkdownPage) => {
    setSelectedPage(page);
    setSelectedSheet(null);
  };

  const renderContent = () => {
    if (activeTab === 1 && searchResults) {
      return (
        <SearchResults
          results={searchResults}
          onItemSelect={(item: any) => {
            console.log('Selected item:', item);
          }}
        />
      );
    }

    if (selectedFile) {
      if (selectedFile.file_type === 'excel' && selectedSheet) {
        return (
          <ExcelSheetView
            sheet={selectedSheet}
            sourceFile={selectedFile}
          />
        );
      } else if (selectedFile.file_type === 'pdf' && selectedPage) {
        return (
          <PDFPageView
            page={selectedPage}
            sourceFile={selectedFile}
          />
        );
      } else {
        return (
          <Box p={3}>
            <Typography variant="h6" gutterBottom>
              {selectedFile.file_name}
            </Typography>
            <Typography color="textSecondary">
              Select a {selectedFile.file_type === 'excel' ? 'sheet' : 'page'} to view content
            </Typography>
          </Box>
        );
      }
    }

    return (
      <Box p={3}>
        <Typography variant="h6" gutterBottom>
          SSR Explorer
        </Typography>
        <Typography color="textSecondary">
          Select a source file to explore its content
        </Typography>
      </Box>
    );
  };

  return (
    <Box sx={{ flexGrow: 1, p: 2 }}>
      <Grid container spacing={2}>
        <Grid item xs={12}>
          <Paper sx={{ p: 2 }}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <TextField
                placeholder="Search across SSR content..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
                sx={{ flexGrow: 1, mr: 1 }}
                size="small"
              />
              <IconButton onClick={handleSearch} disabled={!searchQuery.trim()}>
                <SearchIcon />
              </IconButton>
              <IconButton onClick={loadSourceFiles}>
                <RefreshIcon />
              </IconButton>
            </Box>

            <Tabs value={activeTab} onChange={(_, newValue) => setActiveTab(newValue)}>
              <Tab label="Files" />
              <Tab label="Search Results" />
            </Tabs>
          </Paper>
        </Grid>

        <Grid item xs={3}>
          <SourceFileList
            files={sourceFiles}
            selectedFile={selectedFile}
            onFileSelect={handleFileSelect}
            onSheetSelect={handleSheetSelect}
            onPageSelect={handlePageSelect}
            loading={loading}
          />
        </Grid>

        <Grid item xs={9}>
          <Paper sx={{ p: 2, minHeight: 600 }}>
            {error && (
              <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
                {error}
              </Alert>
            )}

            {loading ? (
              <Box display="flex" justifyContent="center" alignItems="center" minHeight={400}>
                <CircularProgress />
              </Box>
            ) : (
              renderContent()
            )}
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default SSRExplorer;
