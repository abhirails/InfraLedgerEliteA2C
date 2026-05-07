import React, { useState, useMemo, useEffect, useCallback } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { Box, Typography, Button, Stack } from '@mui/material';
import { Add as AddIcon } from '@mui/icons-material';

import { ssrApi } from '../../services/ssrApi';
import WorkspaceShell from '../../components/layout/WorkspaceShell';
import ExplorerToolbar from '../../components/ssr/ExplorerToolbar';
import ExcelWorkspace from '../../components/ssr/ExcelWorkspace';
import PDFWorkspace from '../../components/ssr/PDFWorkspace';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import { SSRSourceFile, SSRSheet, ExplorerRowData, SSRMarkdownPage } from '../../types/ssr';

const SSRExplorerPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  
  // URL-driven state
  const rawSourceFileId = searchParams.get('sourceFile') || searchParams.get('fileId');
  const selectedFileId = rawSourceFileId ? Number(rawSourceFileId) : null;
  const selectedSheetIndex = searchParams.get('sheet') ? Number(searchParams.get('sheet')) : 0;
  const selectedPageId = searchParams.get('pageId') ? Number(searchParams.get('pageId')) : null;
  const targetPageNumber = searchParams.get('page') ? Number(searchParams.get('page')) : null;
  const viewMode = (searchParams.get('view') as 'split' | 'original' | 'markdown') || 'split';
  const density = (searchParams.get('density') as 'compact' | 'standard') || 'compact';

  const [searchQuery, setSearchQuery] = useState('');

  // Fetch Source Files
  const { data: sourceFiles = [], isLoading: filesLoading, refetch: refetchFiles } = useQuery({
    queryKey: ['ssr-source-files-explorer'],
    queryFn: () => ssrApi.getSourceFiles({ limit: 100 }),
  });

  const selectedFile = useMemo(() => 
    sourceFiles.find((f: SSRSourceFile) => f.id === selectedFileId),
    [sourceFiles, selectedFileId]
  );

  const isExcel = selectedFile?.file_type === 'excel';
  const isPdf = selectedFile?.file_type === 'pdf';

  // Excel: Fetch Sheets
  const { data: sheetData, isLoading: sheetsLoading } = useQuery({
    queryKey: ['ssr-sheets', selectedFileId],
    queryFn: () => (selectedFileId && isExcel ? ssrApi.getSheets(selectedFileId) : null),
    enabled: !!selectedFileId && isExcel,
  });

  const sheets = sheetData?.sheets || [];
  const currentSheet = sheets[selectedSheetIndex];

  // Excel: Fetch Row Data
  const { data: rowData, isLoading: rowsLoading } = useQuery({
    queryKey: ['ssr-sheet-data', currentSheet?.id],
    queryFn: () => (currentSheet ? ssrApi.getSheetData(currentSheet.id, { limit: 1000 }) : null),
    enabled: !!currentSheet && isExcel,
  });

  // PDF: Fetch Page List (Metadata)
  const { data: pdfPages = [], isLoading: pdfPagesLoading } = useQuery({
    queryKey: ['ssr-pdf-pages', selectedFileId],
    queryFn: () => (selectedFileId && isPdf ? ssrApi.getPdfPages(selectedFileId) : null),
    enabled: !!selectedFileId && isPdf,
  });

  // PDF: Fetch Single Page Data (Lazy Loading)
  const { data: singlePageResponse, isLoading: pageDataLoading } = useQuery({
    queryKey: ['ssr-page-data', selectedPageId],
    queryFn: () => (selectedPageId ? ssrApi.getPageData(selectedPageId) : null),
    enabled: !!selectedPageId && isPdf,
  });

  // UI Handlers
  const handleFileChange = (id: number) => {
    const file = sourceFiles.find(f => f.id === id);
    setSearchParams({ 
      fileId: id.toString(),
      view: viewMode,
      density
    });
  };

  const handleSheetChange = (index: number) => {
    setSearchParams(prev => {
      prev.set('sheet', index.toString());
      return prev;
    });
  };

  const handlePageSelect = (id: number) => {
    setSearchParams(prev => {
      prev.set('pageId', id.toString());
      return prev;
    });
  };

  const handleViewModeChange = (mode: 'split' | 'original' | 'markdown') => {
    setSearchParams(prev => {
      prev.set('view', mode);
      return prev;
    });
  };

  const handleDensityChange = (d: 'compact' | 'standard') => {
    setSearchParams(prev => {
      prev.set('density', d);
      return prev;
    });
  };

  // PDF Page Synchronization Logic
  useEffect(() => {
    if (!isPdf || !pdfPages || pdfPages.length === 0) return;

    // 1. If we have a target page number (e.g., from Extracted Tables or URL), prioritize syncing it
    if (targetPageNumber) {
      const targetPage = pdfPages.find((p: any) => p.page_number === targetPageNumber);
      if (targetPage && targetPage.id !== selectedPageId) {
        handlePageSelect(targetPage.id);
        return; // handlePageSelect will trigger re-sync
      }
    }

    // 2. Default fallback: If no page is selected, default to the first available page
    if (!selectedPageId && pdfPages.length > 0) {
      handlePageSelect(pdfPages[0].id);
    }
  }, [isPdf, pdfPages, targetPageNumber, selectedPageId]);

  const navigate = useNavigate();

  const toolbar = (
    <ExplorerToolbar
      sourceFiles={sourceFiles.filter(f => f.upload_status === 'completed')}
      selectedFileId={selectedFileId}
      onFileChange={handleFileChange}
      onRefresh={refetchFiles}
      viewMode={viewMode}
      onViewModeChange={handleViewModeChange}
      density={density}
      onDensityChange={handleDensityChange}
      searchQuery={searchQuery}
      onSearchChange={setSearchQuery}
      onSearchSubmit={() => {}} // Search is handled by filtering in workspaces
      loading={filesLoading || sheetsLoading || pdfPagesLoading}
    />
  );

  return (
    <WorkspaceShell
      title="SSR Explorer"
      subtitle={
        selectedFile 
          ? `Analyzing: ${selectedFile.file_name} • ${selectedFile.metadata?.department || 'N/A'} • ${selectedFile.metadata?.version_number || 'N/A'} • ${selectedFile.metadata?.region || 'N/A'}` 
          : 'Intelligent Schedule of Rates Inspector'
      }
      toolbar={toolbar}
      actions={
        isPdf && selectedFileId && (
          <Stack direction="row" spacing={1}>
            <Button
              variant="contained"
              size="small"
              onClick={() =>
                navigate(`/ssr/file-datasets?sourceFile=${selectedFileId}`)
              }
            >
              Open File Dataset
            </Button>
            <Button
              variant="outlined"
              size="small"
              onClick={() =>
                navigate(`/ssr/extracted-tables?sourceFile=${selectedFileId}`)
              }
            >
              View Extracted Tables
            </Button>
          </Stack>
        )
      }
      fullWidth
    >
      {!selectedFileId ? (
        <Box sx={{ flexGrow: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', p: 4, textAlign: 'center' }}>
          <Typography variant="h5" color="text.secondary" gutterBottom>No Source File Selected</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3, maxWidth: 400 }}>
            Select an ingested SSR file from the toolbar above to begin your engineering analysis.
          </Typography>
          <Button variant="contained" startIcon={<AddIcon />} href="/ssr/upload">Upload New SSR</Button>
        </Box>
      ) : isExcel ? (
        <ExcelWorkspace
          sheets={sheets}
          selectedSheetIndex={selectedSheetIndex}
          onSheetChange={handleSheetChange}
          rows={rowData?.rows || []}
          density={density}
          loading={rowsLoading}
        />
      ) : isPdf ? (
        <PDFWorkspace
          pages={pdfPages || []}
          selectedPageId={selectedPageId}
          selectedPageData={singlePageResponse?.page || null}
          onPageSelect={handlePageSelect}
          viewMode={viewMode}
          initialPage={targetPageNumber || undefined}
          initialView={viewMode}
          loading={pdfPagesLoading}
          pageLoading={pageDataLoading}
        />
      ) : (
        <Box sx={{ p: 4 }}><ErrorState message="Unsupported file type or invalid source file." /></Box>
      )}
    </WorkspaceShell>
  );
};

export default SSRExplorerPage;
