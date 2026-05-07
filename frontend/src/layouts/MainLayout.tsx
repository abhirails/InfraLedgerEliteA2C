import React, { Suspense } from 'react';
import { Box, useTheme, useMediaQuery } from '@mui/material';
import { Outlet } from 'react-router-dom';
import Sidebar from '../components/layout/Sidebar';
import Topbar from '../components/layout/Topbar';
import CoPilotWidget from '../components/copilot/CoPilotWidget';
import LoadingState from '../components/common/LoadingState';
import { useUIStore } from '../stores/uiStore';

const MainLayout: React.FC = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const { sidebarCollapsed } = useUIStore();

  const DRAWER_WIDTH = 260;
  const COLLAPSED_WIDTH = 72;
  const TOPBAR_HEIGHT = 56;

  // Actual sidebar width based on state and viewport
  const currentSidebarWidth = isMobile ? 0 : (sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH);

  return (
    <Box sx={{ display: 'flex', height: '100vh', width: '100vw', overflow: 'hidden', backgroundColor: 'background.default' }}>
      <Topbar />
      <Sidebar />
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          display: 'flex',
          flexDirection: 'column',
          height: '100vh',
          width: `calc(100vw - ${currentSidebarWidth}px)`,
          ml: `${currentSidebarWidth}px`,
          mt: `${TOPBAR_HEIGHT}px`,
          transition: theme.transitions.create(['margin-left', 'width'], {
            easing: theme.transitions.easing.sharp,
            duration: theme.transitions.duration.shorter,
          }),
          overflow: 'hidden', // Page content should scroll internally
        }}
      >
        <Box sx={{ flexGrow: 1, overflow: 'auto', position: 'relative' }}>
          <Suspense fallback={<LoadingState />}>
            <Outlet />
          </Suspense>
        </Box>
      </Box>
      <CoPilotWidget />
    </Box>
  );
};

export default MainLayout;
