import React from 'react';
import { Box, Typography, Button, Paper, alpha } from '@mui/material';
import { ErrorOutline as ErrorIcon, Refresh as RefreshIcon } from '@mui/icons-material';

interface ErrorStateProps {
  message?: string;
  onRetry?: () => void;
  fullScreen?: boolean;
}

const ErrorState: React.FC<ErrorStateProps> = ({ 
  message = 'An unexpected error occurred while loading data.', 
  onRetry,
  fullScreen = false
}) => {
  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: fullScreen ? '100vh' : '100%',
        width: '100%',
        p: 4,
        textAlign: 'center',
        backgroundColor: fullScreen ? 'background.default' : 'transparent',
      }}
    >
      <Paper
        elevation={0}
        sx={{
          p: 6,
          maxWidth: 500,
          borderRadius: 4,
          border: '1px solid',
          borderColor: 'error.light',
          backgroundColor: alpha('#ef4444', 0.02),
        }}
      >
        <ErrorIcon sx={{ fontSize: 48, color: 'error.main', mb: 2 }} />
        <Typography variant="h6" gutterBottom sx={{ fontWeight: 800 }}>
          System Error
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mb: 4, lineHeight: 1.6 }}>
          {message}
        </Typography>
        {onRetry && (
          <Button
            variant="contained"
            color="primary"
            startIcon={<RefreshIcon />}
            onClick={onRetry}
            sx={{ px: 4 }}
          >
            Retry Request
          </Button>
        )}
      </Paper>
    </Box>
  );
};

export default ErrorState;
