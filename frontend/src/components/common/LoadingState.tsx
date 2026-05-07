import React from 'react';
import { Box, CircularProgress, Typography, alpha, useTheme } from '@mui/material';

interface LoadingStateProps {
  message?: string;
  fullScreen?: boolean;
}

const LoadingState: React.FC<LoadingStateProps> = ({ 
  message = 'Processing engineering data...', 
  fullScreen = false 
}) => {
  const theme = useTheme();

  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: fullScreen ? '100vh' : '100%',
        width: '100%',
        backgroundColor: fullScreen ? 'background.default' : 'transparent',
        p: 4,
        zIndex: 100,
      }}
    >
      <Box sx={{ position: 'relative', display: 'inline-flex', mb: 3 }}>
        <CircularProgress
          variant="determinate"
          sx={{ color: (theme) => alpha(theme.palette.primary.main, 0.1) }}
          size={56}
          thickness={4}
          value={100}
        />
        <CircularProgress
          variant="indeterminate"
          disableShrink
          sx={{
            color: 'primary.main',
            animationDuration: '600ms',
            position: 'absolute',
            left: 0,
          }}
          size={56}
          thickness={4}
        />
      </Box>
      <Typography 
        variant="subtitle2" 
        sx={{ 
          fontWeight: 700, 
          color: 'text.secondary',
          letterSpacing: '0.05em',
          textTransform: 'uppercase'
        }}
      >
        {message}
      </Typography>
      {fullScreen && (
        <Typography variant="caption" sx={{ mt: 2, color: 'text.disabled', fontWeight: 600 }}>
          INFRALEDGER ELITE A2C
        </Typography>
      )}
    </Box>
  );
};

export default LoadingState;
