import React from 'react';
import {
  AppBar,
  Toolbar,
  Typography,
  IconButton,
  Badge,
  Box,
  Menu,
  MenuItem,
  Avatar,
  Divider,
  ListItemIcon,
  ListItemText,
  Tooltip,
  alpha,
  useTheme,
  useMediaQuery,
  Breadcrumbs,
  Link,
} from '@mui/material';
import {
  NotificationsOutlined as NotificationsIcon,
  AutoAwesomeOutlined as CoPilotIcon,
  LogoutOutlined as LogoutIcon,
  PersonOutline as PersonIcon,
  SettingsOutlined as SettingsIcon,
  BusinessOutlined as BusinessIcon,
  Menu as MenuIcon,
  Search as SearchIcon,
  NavigateNext as NavigateNextIcon,
} from '@mui/icons-material';
import { Link as RouterLink, useNavigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../../stores/authStore';
import { useUIStore } from '../../stores/uiStore';
import { ROLE_LABELS } from '../../types/auth';

const Topbar: React.FC = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const navigate = useNavigate();
  const location = useLocation();
  const { user, logout } = useAuthStore();
  const { setCopilotOpen, toggleSidebar, sidebarCollapsed } = useUIStore();

  const [anchorEl, setAnchorEl] = React.useState<null | HTMLElement>(null);

  const pathnames = location.pathname.split('/').filter((x) => x);
  const DRAWER_WIDTH = 260;
  const COLLAPSED_WIDTH = 72;
  const TOPBAR_HEIGHT = 56;

  const currentSidebarWidth = isMobile ? 0 : (sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH);

  return (
    <AppBar
      position="fixed"
      elevation={0}
      sx={{
        width: `calc(100% - ${currentSidebarWidth}px)`,
        ml: `${currentSidebarWidth}px`,
        zIndex: (theme) => theme.zIndex.drawer + 1,
        backgroundColor: 'rgba(255, 255, 255, 0.8)',
        backdropFilter: 'blur(12px)',
        color: 'text.primary',
        borderBottom: '1px solid #e2e8f0',
        transition: theme.transitions.create(['width', 'margin-left'], {
          easing: theme.transitions.easing.sharp,
          duration: theme.transitions.duration.shorter,
        }),
      }}
    >
      <Toolbar sx={{ minHeight: `${TOPBAR_HEIGHT}px !important`, px: { xs: 1.5, md: 3 } }}>
        <IconButton
          color="inherit"
          aria-label="open drawer"
          edge="start"
          onClick={toggleSidebar}
          sx={{ mr: 1, display: { md: 'none' } }}
        >
          <MenuIcon fontSize="small" />
        </IconButton>

        <Box sx={{ display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
          <Breadcrumbs 
            separator={<NavigateNextIcon sx={{ fontSize: 14 }} />} 
            aria-label="breadcrumb"
            sx={{ 
              '& .MuiBreadcrumbs-li': { fontSize: '0.7rem', color: 'text.secondary', fontWeight: 500 },
              mb: -0.2
            }}
          >
            <Link component={RouterLink} underline="hover" color="inherit" to="/dashboard" sx={{ display: 'flex', alignItems: 'center' }}>
              InfraLedger
            </Link>
            {pathnames.map((value, index) => {
              const last = index === pathnames.length - 1;
              const to = `/${pathnames.slice(0, index + 1).join('/')}`;
              return last ? (
                <Typography key={to} color="text.primary" sx={{ fontSize: '0.7rem', fontWeight: 600, textTransform: 'capitalize' }}>
                  {value.replace(/-/g, ' ')}
                </Typography>
              ) : (
                <Link key={to} component={RouterLink} underline="hover" color="inherit" to={to} sx={{ textTransform: 'capitalize' }}>
                  {value.replace(/-/g, ' ')}
                </Link>
              );
            })}
          </Breadcrumbs>
          <Typography variant="subtitle2" sx={{ fontWeight: 800, color: 'text.primary', lineHeight: 1.2, whiteSpace: 'nowrap' }}>
            {pathnames[pathnames.length - 1]?.replace(/-/g, ' ').toUpperCase() || 'DASHBOARD'}
          </Typography>
        </Box>

        <Box sx={{ flexGrow: 1 }} />

        <Box sx={{ display: 'flex', alignItems: 'center', gap: { xs: 0.5, md: 1 } }}>
          <Tooltip title="Global Search">
            <IconButton size="small" sx={{ color: 'text.secondary' }}>
              <SearchIcon fontSize="small" />
            </IconButton>
          </Tooltip>

          <Tooltip title="AI CoPilot">
            <IconButton
              size="small"
              onClick={() => setCopilotOpen(true)}
              sx={{
                color: 'primary.main',
                backgroundColor: alpha(theme.palette.primary.main, 0.05),
                '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.1) },
              }}
            >
              <CoPilotIcon fontSize="small" />
            </IconButton>
          </Tooltip>

          <Tooltip title="Notifications">
            <IconButton size="small" sx={{ color: 'text.secondary' }}>
              <Badge badgeContent={0} color="error" variant="dot">
                <NotificationsIcon fontSize="small" />
              </Badge>
            </IconButton>
          </Tooltip>

          <Divider orientation="vertical" flexItem sx={{ mx: 1, height: 20, my: 'auto' }} />

          <Box
            sx={{
              display: 'flex',
              alignItems: 'center',
              cursor: 'pointer',
              padding: '2px 4px',
              borderRadius: 1.5,
              transition: 'all 0.2s',
              '&:hover': { backgroundColor: '#f1f5f9' }
            }}
            onClick={(e) => setAnchorEl(e.currentTarget)}
          >
            <Avatar
              sx={{
                width: 28,
                height: 28,
                fontSize: '0.75rem',
                bgcolor: 'primary.main',
                fontWeight: 700
              }}
            >
              {user?.username?.charAt(0).toUpperCase() || 'U'}
            </Avatar>
            {!isMobile && (
              <Box sx={{ ml: 1, display: { xs: 'none', sm: 'block' } }}>
                <Typography variant="caption" sx={{ fontWeight: 800, color: 'text.primary', display: 'block', lineHeight: 1 }}>
                  {user?.username}
                </Typography>
                <Typography variant="caption" sx={{ color: 'text.secondary', fontSize: '10px' }}>
                  {user?.role ? ROLE_LABELS[user.role] : 'Admin'}
                </Typography>
              </Box>
            )}
          </Box>
        </Box>

        <Menu
          anchorEl={anchorEl}
          open={Boolean(anchorEl)}
          onClose={() => setAnchorEl(null)}
          transformOrigin={{ horizontal: 'right', vertical: 'top' }}
          anchorOrigin={{ horizontal: 'right', vertical: 'bottom' }}
          PaperProps={{
            elevation: 4,
            sx: {
              mt: 1,
              minWidth: 180,
              borderRadius: 2,
              border: '1px solid #e2e8f0',
              '& .MuiMenuItem-root': {
                px: 1.5,
                py: 0.75,
                borderRadius: 1,
                mx: 0.75,
                my: 0.25,
                fontSize: '0.8125rem'
              }
            }
          }}
        >
          <MenuItem onClick={() => setAnchorEl(null)}>
            <ListItemIcon><PersonIcon fontSize="small" /></ListItemIcon>
            <ListItemText primary="My Profile" />
          </MenuItem>
          <MenuItem onClick={() => setAnchorEl(null)}>
            <ListItemIcon><SettingsIcon fontSize="small" /></ListItemIcon>
            <ListItemText primary="Settings" />
          </MenuItem>
          <Divider sx={{ my: 0.5 }} />
          <MenuItem onClick={() => { setAnchorEl(null); logout(); }} sx={{ color: 'error.main' }}>
            <ListItemIcon><LogoutIcon fontSize="small" color="error" /></ListItemIcon>
            <ListItemText primary="Logout" />
          </MenuItem>
        </Menu>
      </Toolbar>
    </AppBar>
  );
};

export default Topbar;
