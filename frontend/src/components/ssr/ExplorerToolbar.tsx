import React from 'react';
import { 
  Stack, 
  FormControl, 
  InputLabel, 
  Select, 
  MenuItem, 
  TextField, 
  IconButton, 
  Tooltip, 
  Divider, 
  ToggleButtonGroup, 
  ToggleButton, 
  Typography,
  alpha,
  useTheme,
  Box,
  CircularProgress
} from '@mui/material';
import { 
  Refresh as RefreshIcon, 
  Search as SearchIcon, 
  FileDownload as ExportIcon,
  ViewQuilt as SplitViewIcon,
  Description as MarkdownViewIcon,
  Visibility as OriginalViewIcon,
  DensityMedium as MediumDensityIcon,
  DensitySmall as CompactDensityIcon,
} from '@mui/icons-material';

interface ExplorerToolbarProps {
  sourceFiles: any[];
  selectedFileId: number | null;
  onFileChange: (id: number) => void;
  onRefresh: () => void;
  viewMode: 'split' | 'original' | 'markdown';
  onViewModeChange: (mode: 'split' | 'original' | 'markdown') => void;
  density: 'compact' | 'standard';
  onDensityChange: (density: 'compact' | 'standard') => void;
  searchQuery: string;
  onSearchChange: (val: string) => void;
  onSearchSubmit: () => void;
  loading?: boolean;
}

const ExplorerToolbar: React.FC<ExplorerToolbarProps> = ({
  sourceFiles,
  selectedFileId,
  onFileChange,
  onRefresh,
  viewMode,
  onViewModeChange,
  density,
  onDensityChange,
  searchQuery,
  onSearchChange,
  onSearchSubmit,
  loading = false,
}) => {
  const theme = useTheme();

  return (
    <Stack direction="row" spacing={2} alignItems="center" flexWrap="wrap">
      <FormControl size="small" sx={{ minWidth: 240 }}>
        <InputLabel id="source-file-label">Source File</InputLabel>
        <Select
          labelId="source-file-label"
          value={selectedFileId || ''}
          label="Source File"
          onChange={(e) => onFileChange(Number(e.target.value))}
          disabled={loading}
          sx={{ backgroundColor: 'background.paper' }}
        >
          {sourceFiles.map((file) => (
            <MenuItem key={file.id} value={file.id}>
              <Stack direction="row" spacing={1} alignItems="center">
                <Box 
                  sx={{ 
                    width: 8, 
                    height: 8, 
                    borderRadius: '50%', 
                    bgcolor: file.file_type === 'excel' ? '#10b981' : '#3b82f6' 
                  }} 
                />
                <Typography variant="body2">{file.file_name}</Typography>
                <Typography variant="caption" color="text.secondary">
                  ({file.file_type.toUpperCase()})
                </Typography>
              </Stack>
            </MenuItem>
          ))}
        </Select>
      </FormControl>

      <TextField
        size="small"
        placeholder="Search items (Press Enter)..."
        value={searchQuery}
        onChange={(e) => onSearchChange(e.target.value)}
        onKeyDown={(e) => e.key === 'Enter' && onSearchSubmit()}
        disabled={!selectedFileId || loading}
        InputProps={{
          startAdornment: <SearchIcon fontSize="small" sx={{ mr: 1, color: 'text.secondary' }} />,
        }}
        sx={{ minWidth: 300, backgroundColor: 'background.paper' }}
      />

      <Box sx={{ flexGrow: 1 }} />

      <Stack direction="row" spacing={1} alignItems="center">
        <ToggleButtonGroup
          size="small"
          value={viewMode}
          exclusive
          onChange={(_, val) => val && onViewModeChange(val)}
          aria-label="view mode"
        >
          <ToggleButton value="split" aria-label="split view">
            <Tooltip title="Split View"><SplitViewIcon fontSize="small" /></Tooltip>
          </ToggleButton>
          <ToggleButton value="markdown" aria-label="markdown view">
            <Tooltip title="Markdown View"><MarkdownViewIcon fontSize="small" /></Tooltip>
          </ToggleButton>
          <ToggleButton value="original" aria-label="original view">
            <Tooltip title="Original Preview"><OriginalViewIcon fontSize="small" /></Tooltip>
          </ToggleButton>
        </ToggleButtonGroup>

        <Divider orientation="vertical" flexItem sx={{ mx: 0.5 }} />

        <ToggleButtonGroup
          size="small"
          value={density}
          exclusive
          onChange={(_, val) => val && onDensityChange(val)}
          aria-label="density"
        >
          <ToggleButton value="standard" aria-label="standard density">
            <Tooltip title="Standard Density"><MediumDensityIcon fontSize="small" /></Tooltip>
          </ToggleButton>
          <ToggleButton value="compact" aria-label="compact density">
            <Tooltip title="Compact Density"><CompactDensityIcon fontSize="small" /></Tooltip>
          </ToggleButton>
        </ToggleButtonGroup>

        <Divider orientation="vertical" flexItem sx={{ mx: 0.5 }} />

        <Tooltip title="Refresh Data">
          <IconButton onClick={onRefresh} disabled={loading || !selectedFileId} size="small">
            {loading ? <CircularProgress size={18} /> : <RefreshIcon fontSize="small" />}
          </IconButton>
        </Tooltip>

        <Tooltip title="Export Analysis">
          <IconButton disabled={loading || !selectedFileId} size="small">
            <ExportIcon fontSize="small" />
          </IconButton>
        </Tooltip>
      </Stack>
    </Stack>
  );
};

export default ExplorerToolbar;
