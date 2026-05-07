import React from 'react';
import { Box, Typography, Stack, Divider, Paper, alpha, useTheme } from '@mui/material';

interface WorkspaceShellProps {
  title?: string;
  subtitle?: string;
  actions?: React.ReactNode;
  toolbar?: React.ReactNode;
  children: React.ReactNode;
  fullWidth?: boolean;
  padding?: number | string | object;
  loading?: boolean;
}

const WorkspaceShell: React.FC<WorkspaceShellProps> = ({
  title,
  subtitle,
  actions,
  toolbar,
  children,
  fullWidth = true,
  padding = { xs: 1.5, md: 3 },
  loading = false,
}) => {
  const theme = useTheme();

  return (
    <Box 
      sx={{ 
        display: 'flex', 
        flexDirection: 'column', 
        height: '100%', 
        width: '100%',
        backgroundColor: 'background.default',
        position: 'relative'
      }}
    >
      {/* Header Area */}
      {(title || subtitle || actions) && (
        <Box 
          sx={{ 
            px: padding, 
            py: 2, 
            backgroundColor: 'background.paper', 
            borderBottom: '1px solid',
            borderColor: 'divider',
          }}
        >
          <Stack direction="row" justifyContent="space-between" alignItems="center">
            <Box>
              {title && (
                <Typography variant="h5" sx={{ fontWeight: 800, color: 'text.primary', letterSpacing: '-0.02em' }}>
                  {title}
                </Typography>
              )}
              {subtitle && (
                <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5 }}>
                  {subtitle}
                </Typography>
              )}
            </Box>
            {actions && <Stack direction="row" spacing={1.5}>{actions}</Stack>}
          </Stack>
        </Box>
      )}

      {/* Toolbar Area */}
      {toolbar && (
        <Paper 
          elevation={0}
          sx={{ 
            px: padding, 
            py: 1.5, 
            backgroundColor: alpha(theme.palette.background.paper, 0.7),
            backdropFilter: 'blur(8px)',
            borderBottom: '1px solid',
            borderColor: 'divider',
            zIndex: 10,
            borderRadius: 0
          }}
        >
          {toolbar}
        </Paper>
      )}

      {/* Content Area */}
      <Box 
        sx={{ 
          flexGrow: 1, 
          overflow: 'auto',
          width: '100%',
          display: 'flex',
          flexDirection: 'column',
          p: fullWidth ? 0 : padding,
        }}
      >
        <Box sx={{ 
          maxWidth: fullWidth ? '100%' : '1600px', 
          mx: fullWidth ? 0 : 'auto',
          width: '100%',
          flexGrow: 1,
          display: 'flex',
          flexDirection: 'column'
        }}>
          {children}
        </Box>
      </Box>
    </Box>
  );
};

export default WorkspaceShell;
