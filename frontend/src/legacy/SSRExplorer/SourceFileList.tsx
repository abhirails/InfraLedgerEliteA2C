import React from 'react';
import { List, ListItem, ListItemText, Typography, CircularProgress, Box } from '@mui/material';
import { SSRSourceFile, SSRSheet, SSRMarkdownPage } from '../../types/ssr';

interface SourceFileListProps {
  files: SSRSourceFile[];
  selectedFile: SSRSourceFile | null;
  onFileSelect: (file: SSRSourceFile) => void;
  onSheetSelect: (sheet: SSRSheet) => void;
  onPageSelect: (page: SSRMarkdownPage) => void;
  loading: boolean;
}

const SourceFileList: React.FC<SourceFileListProps> = ({ files, selectedFile, onFileSelect, loading }) => {
  if (loading) return <CircularProgress />;
  return (
    <List>
      {files.map(file => (
        <ListItem button key={file.id} selected={selectedFile?.id === file.id} onClick={() => onFileSelect(file)}>
          <ListItemText primary={file.file_name} secondary={file.file_type} />
        </ListItem>
      ))}
    </List>
  );
};

export default SourceFileList;
