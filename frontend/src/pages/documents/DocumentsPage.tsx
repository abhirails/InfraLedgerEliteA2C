import React, { useState, useCallback } from 'react';
import {
  Box,
  Card,
  Button,
  LinearProgress,
  Alert,
} from '@mui/material';
import { CloudUpload as UploadIcon } from '@mui/icons-material';
import { useMutation } from '@tanstack/react-query';
import { documentApi } from '../../services/documentApi';
import PageHeader from '../../components/common/PageHeader';

const DocumentsPage: React.FC = () => {
  const [uploadStatus, setUploadStatus] = useState<string | null>(null);

  const uploadMutation = useMutation({
    mutationFn: async (file: File) => {
      setUploadStatus('uploading');
      const result = await documentApi.uploadDocument(file);
      setUploadStatus('uploaded');
      return result;
    },
    onSuccess: () => {
      setTimeout(() => setUploadStatus(null), 5000);
    },
    onError: () => {
      setUploadStatus('error');
    },
  });

  const handleFileSelect = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      uploadMutation.mutate(file);
    }
  }, [uploadMutation]);

  return (
    <Box>
      <PageHeader
        title="Documents"
        subtitle="Upload and manage project documents"
      />

      <Card variant="outlined" sx={{ p: 3, textAlign: 'center' }}>
        <Button
          variant="outlined"
          component="label"
          startIcon={<UploadIcon />}
          sx={{ height: 120, width: '100%', maxWidth: 400, border: '2px dashed', borderColor: 'divider' }}
          disabled={uploadMutation.isPending}
        >
          {uploadMutation.isPending ? 'Uploading...' : 'Click to upload a document (PDF)'}
          <input type="file" hidden accept=".pdf" onChange={handleFileSelect} />
        </Button>

        {uploadMutation.isPending && <LinearProgress sx={{ mt: 2, maxWidth: 400, mx: 'auto' }} />}

        {uploadStatus === 'uploaded' && (
          <Alert severity="success" sx={{ mt: 2, maxWidth: 400, mx: 'auto' }}>
            Document uploaded and processing started.
          </Alert>
        )}

        {uploadStatus === 'error' && (
          <Alert severity="error" sx={{ mt: 2, maxWidth: 400, mx: 'auto' }}>
            Upload failed. Please try again.
          </Alert>
        )}
      </Card>
    </Box>
  );
};

export default DocumentsPage;
