import React from 'react';
import { Outlet, useNavigate, useLocation } from 'react-router-dom';
import {
  Box, Drawer, List, ListItemButton, ListItemIcon, ListItemText,
  AppBar, Toolbar, Typography, IconButton, Avatar,
} from '@mui/material';
import {
  Dashboard as DashIcon, Description as SSRIcon,
  Calculate as EstIcon, Approval as ApprovIcon,
  Receipt as BillIcon,
} from '@mui/icons-material';

const DRAWER_WIDTH = 240;

const navItems = [
  { path: '/dashboard', label: 'Dashboard', icon: <DashIcon /> },
  { path: '/ssr', label: 'SSR Explorer', icon: <SSRIcon /> },
  { path: '/estimates/new', label: 'New Estimate', icon: <EstIcon /> },
  { path: '/approvals', label: 'Approvals', icon: <ApprovIcon /> },
  { path: '/billing/mb/new', label: 'Measurement Book', icon: <BillIcon /> },
];

const Layout: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();

  return (
    <Box sx={{ display: 'flex' }}>
      <AppBar position="fixed" sx={{ zIndex: theme => theme.zIndex.drawer + 1 }}>
        <Toolbar>
          <Typography variant="h6" sx={{ flexGrow: 1 }}>InfraLedger Elite</Typography>
          <IconButton><Avatar /></IconButton>
        </Toolbar>
      </AppBar>

      <Drawer variant="permanent" sx={{
        width: DRAWER_WIDTH,
        '& .MuiDrawer-paper': { width: DRAWER_WIDTH },
      }}>
        <Toolbar />
        <List>
          {navItems.map(item => (
            <ListItemButton
              key={item.path}
              selected={location.pathname === item.path}
              onClick={() => navigate(item.path)}
            >
              <ListItemIcon>{item.icon}</ListItemIcon>
              <ListItemText primary={item.label} />
            </ListItemButton>
          ))}
        </List>
      </Drawer>

      <Box component="main" sx={{ flexGrow: 1, p: 3 }}>
        <Toolbar />
        <Outlet />
      </Box>
    </Box>
  );
};

export default Layout;
