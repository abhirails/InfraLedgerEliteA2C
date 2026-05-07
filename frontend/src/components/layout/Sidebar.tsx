import React from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import {
  Drawer,
  List,
  ListItem,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Box,
  Typography,
  IconButton,
  Collapse,
  alpha,
  Tooltip,
  useTheme,
  useMediaQuery,
} from '@mui/material';
import {
  DashboardOutlined as DashboardIcon,
  LayersOutlined as VersionIcon,
  CalculateOutlined as EstimateIcon,
  GavelOutlined as TenderIcon,
  AccountTreeOutlined as WorkflowIcon,
  ReceiptOutlined as BillingIcon,
  BarChartOutlined as AnalyticsIcon,
  DescriptionOutlined as DocumentsIcon,
  ExpandLess,
  ExpandMore,
  ChevronLeft as ChevronLeftIcon,
  ChevronRight as ChevronRightIcon,
  AutoAwesomeOutlined as AIIcon,
} from '@mui/icons-material';
import { useUIStore } from '../../stores/uiStore';

interface NavItem {
  label: string;
  icon: React.ReactElement;
  path?: string;
  children?: { label: string; path: string }[];
}

const NAV_ITEMS: NavItem[] = [
  { label: 'Dashboard', icon: <DashboardIcon />, path: '/dashboard' },
  {
    label: 'SSR Center',
    icon: <VersionIcon />,
    children: [
      { label: 'Upload SSR', path: '/ssr/upload' },
      { label: 'SSR Explorer', path: '/ssr/explorer' },
      { label: 'Extracted Tables', path: '/ssr/extracted-tables' },
      { label: 'File Datasets', path: '/ssr/file-datasets' },
      { label: 'AI Markdown Builder', path: '/ssr/ai-markdown-dataset?sourceFile=21' },
      { label: 'Version Manager', path: '/ssr/versions' },
      { label: 'Review & Promote', path: '/ssr/review' },
    ],
  },
  {
    label: 'Estimates',
    icon: <EstimateIcon />,
    children: [
      { label: 'Estimate List', path: '/estimates' },
      { label: 'Create Estimate', path: '/estimates/create' },
    ],
  },
  {
    label: 'Tenders',
    icon: <TenderIcon />,
    children: [
      { label: 'Tender List', path: '/tenders' },
      { label: 'Bid Evaluation', path: '/tenders/bid-evaluation' },
    ],
  },
  { label: 'Workflow', icon: <WorkflowIcon />, path: '/workflow' },
  {
    label: 'Billing',
    icon: <BillingIcon />,
    children: [
      { label: 'Measurement Books', path: '/billing/measurement-books' },
      { label: 'RA Bills', path: '/billing/ra-bills' },
    ],
  },
  { label: 'Analytics', icon: <AnalyticsIcon />, path: '/analytics' },
  { label: 'Documents', icon: <DocumentsIcon />, path: '/documents' },
];

const DRAWER_WIDTH = 260;
const COLLAPSED_WIDTH = 72;

const Sidebar: React.FC = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const location = useLocation();
  const navigate = useNavigate();
  
  const { 
    sidebarOpen, 
    setSidebarOpen, 
    sidebarCollapsed, 
    toggleSidebarCollapsed 
  } = useUIStore();

  const [openGroups, setOpenGroups] = React.useState<Record<string, boolean>>({
    'SSR Center': true,
  });

  const toggleGroup = (label: string) => {
    if (sidebarCollapsed && !isMobile) {
      toggleSidebarCollapsed();
      setOpenGroups((prev) => ({ ...prev, [label]: true }));
    } else {
      setOpenGroups((prev) => ({ ...prev, [label]: !prev[label] }));
    }
  };

  const isActive = (path: string) => location.pathname === path;
  const isGroupActive = (children: { path: string }[]) =>
    children.some((c) => location.pathname.startsWith(c.path));

  const handleNavigate = (path: string) => {
    navigate(path);
    if (isMobile) setSidebarOpen(false);
  };

  React.useEffect(() => {
    if (isMobile) {
      setSidebarOpen(false);
    }
  }, [location.pathname, isMobile, setSidebarOpen]);

  const drawerContent = (
    <Box sx={{ height: '100%', display: 'flex', flexDirection: 'column', backgroundColor: '#0f172a', color: 'white' }}>
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: (sidebarCollapsed && !isMobile) ? 'center' : 'space-between',
          px: (sidebarCollapsed && !isMobile) ? 0 : 2,
          py: 2,
          minHeight: 56,
        }}
      >
        {(!sidebarCollapsed || isMobile) && (
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <Box
              sx={{
                width: 28,
                height: 28,
                borderRadius: 0.75,
                backgroundColor: 'primary.main',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                boxShadow: '0 0 12px rgba(37, 99, 235, 0.4)',
              }}
            >
              <Typography variant="h6" color="white" sx={{ fontWeight: 900, fontSize: '1rem' }}>
                I
              </Typography>
            </Box>
            <Typography variant="subtitle1" sx={{ fontWeight: 800, color: 'white', letterSpacing: '-0.02em' }}>
              InfraLedger
            </Typography>
          </Box>
        )}
        {!isMobile && (
          <IconButton
            size="small"
            onClick={toggleSidebarCollapsed}
            sx={{ color: 'rgba(255,255,255,0.5)', '&:hover': { color: 'white', backgroundColor: 'rgba(255,255,255,0.05)' } }}
          >
            {sidebarCollapsed ? <ChevronRightIcon /> : <ChevronLeftIcon />}
          </IconButton>
        )}
      </Box>

      <List sx={{ px: 0, pb: 2, flexGrow: 1, overflowY: 'auto', overflowX: 'hidden' }}>
        {NAV_ITEMS.map((item) => {
          const hasChildren = !!item.children;
          const groupActive = hasChildren ? isGroupActive(item.children!) : false;
          const singleActive = item.path ? isActive(item.path) : false;
          const isSelected = hasChildren ? groupActive : singleActive;

          if (hasChildren) {
            return (
              <React.Fragment key={item.label}>
                <ListItem disablePadding sx={{ display: 'block' }}>
                  <Tooltip title={(sidebarCollapsed && !isMobile) ? item.label : ""} placement="right">
                    <ListItemButton
                      onClick={() => toggleGroup(item.label)}
                      selected={isSelected}
                      sx={{
                        minHeight: 40,
                        justifyContent: (sidebarCollapsed && !isMobile) ? 'center' : 'initial',
                        px: 2,
                        mx: 1,
                        borderRadius: 1.5,
                        mb: 0.5,
                        backgroundColor: isSelected ? alpha(theme.palette.primary.main, 0.15) : 'transparent',
                        '&:hover': { backgroundColor: alpha('#ffffff', 0.05) },
                        '&.Mui-selected': {
                          backgroundColor: alpha(theme.palette.primary.main, 0.2),
                          '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.3) },
                        },
                      }}
                    >
                      <ListItemIcon
                        sx={{
                          minWidth: 0,
                          mr: (sidebarCollapsed && !isMobile) ? 0 : 1.5,
                          justifyContent: 'center',
                          color: isSelected ? 'primary.main' : 'rgba(255,255,255,0.5)',
                        }}
                      >
                        {item.icon}
                      </ListItemIcon>
                      {(!sidebarCollapsed || isMobile) && (
                        <>
                          <ListItemText
                            primary={item.label}
                            primaryTypographyProps={{
                              fontSize: '0.8125rem',
                              fontWeight: isSelected ? 700 : 500,
                              color: isSelected ? 'white' : 'rgba(255,255,255,0.7)',
                            }}
                          />
                          {openGroups[item.label] ? (
                            <ExpandLess sx={{ fontSize: 16, color: 'rgba(255,255,255,0.3)' }} />
                          ) : (
                            <ExpandMore sx={{ fontSize: 16, color: 'rgba(255,255,255,0.3)' }} />
                          )}
                        </>
                      )}
                    </ListItemButton>
                  </Tooltip>
                </ListItem>
                {(!sidebarCollapsed || isMobile) && (
                  <Collapse in={openGroups[item.label]} timeout="auto" unmountOnExit>
                    <List disablePadding sx={{ mb: 1 }}>
                      {item.children!.map((child) => {
                        const childActive = isActive(child.path);
                        return (
                          <ListItem key={child.path} disablePadding sx={{ display: 'block' }}>
                            <ListItemButton
                              onClick={() => handleNavigate(child.path)}
                              selected={childActive}
                              sx={{
                                minHeight: 32,
                                pl: 5.5,
                                pr: 2,
                                mx: 1,
                                borderRadius: 1.25,
                                mb: 0.25,
                                '&:hover': { backgroundColor: alpha('#ffffff', 0.03) },
                                backgroundColor: childActive ? alpha(theme.palette.primary.main, 0.1) : 'transparent',
                                '&.Mui-selected': {
                                  backgroundColor: alpha(theme.palette.primary.main, 0.1),
                                  '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.15) },
                                },
                              }}
                            >
                              <ListItemText
                                primary={child.label}
                                primaryTypographyProps={{
                                  fontSize: '0.75rem',
                                  fontWeight: childActive ? 700 : 500,
                                  color: childActive ? 'white' : 'rgba(255,255,255,0.5)',
                                }}
                              />
                            </ListItemButton>
                          </ListItem>
                        );
                      })}
                    </List>
                  </Collapse>
                )}
              </React.Fragment>
            );
          }

          return (
            <ListItem key={item.label} disablePadding sx={{ display: 'block' }}>
              <Tooltip title={(sidebarCollapsed && !isMobile) ? item.label : ""} placement="right">
                <ListItemButton
                  onClick={() => item.path && handleNavigate(item.path)}
                  selected={isSelected}
                  sx={{
                    minHeight: 40,
                    justifyContent: (sidebarCollapsed && !isMobile) ? 'center' : 'initial',
                    px: 2,
                    mx: 1,
                    borderRadius: 1.5,
                    mb: 0.5,
                    '&:hover': { backgroundColor: alpha('#ffffff', 0.05) },
                    backgroundColor: isSelected ? theme.palette.primary.main : 'transparent',
                    '&.Mui-selected': {
                      backgroundColor: theme.palette.primary.main,
                      boxShadow: `0 4px 12px ${alpha(theme.palette.primary.main, 0.3)}`,
                      '&:hover': { backgroundColor: theme.palette.primary.dark },
                    },
                  }}
                >
                  <ListItemIcon
                    sx={{
                      minWidth: 0,
                      mr: (sidebarCollapsed && !isMobile) ? 0 : 1.5,
                      justifyContent: 'center',
                      color: isSelected ? 'white' : 'rgba(255,255,255,0.5)',
                    }}
                  >
                    {item.icon}
                  </ListItemIcon>
                  {(!sidebarCollapsed || isMobile) && (
                    <ListItemText
                      primary={item.label}
                      primaryTypographyProps={{
                        fontSize: '0.8125rem',
                        fontWeight: isSelected ? 700 : 500,
                        color: isSelected ? 'white' : 'rgba(255,255,255,0.7)',
                      }}
                    />
                  )}
                </ListItemButton>
              </Tooltip>
            </ListItem>
          );
        })}
      </List>

      <Box sx={{ p: 1.5, mt: 'auto', borderTop: '1px solid rgba(255,255,255,0.05)' }}>
        <ListItemButton
          onClick={() => handleNavigate('/copilot')}
          sx={{
            minHeight: 40,
            borderRadius: 1.5,
            backgroundColor: alpha(theme.palette.primary.main, 0.1),
            '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.2) },
          }}
        >
          <ListItemIcon sx={{ minWidth: 0, mr: (sidebarCollapsed && !isMobile) ? 0 : 1.5, color: 'primary.main' }}>
            <AIIcon fontSize="small" />
          </ListItemIcon>
          {(!sidebarCollapsed || isMobile) && (
            <ListItemText
              primary="AI CoPilot"
              primaryTypographyProps={{ fontSize: '0.8125rem', fontWeight: 700, color: 'white' }}
            />
          )}
        </ListItemButton>
      </Box>
    </Box>
  );

  return (
    <Box
      component="nav"
      sx={{ 
        width: { md: sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH }, 
        flexShrink: { md: 0 },
        position: 'fixed',
        left: 0,
        top: 0,
        height: '100vh',
        zIndex: (theme) => theme.zIndex.drawer,
        transition: theme.transitions.create('width', {
          easing: theme.transitions.easing.sharp,
          duration: theme.transitions.duration.shorter,
        }),
      }}
    >
      <Drawer
        variant={isMobile ? 'temporary' : 'permanent'}
        open={isMobile ? sidebarOpen : true}
        onClose={() => setSidebarOpen(false)}
        ModalProps={{ keepMounted: true }}
        sx={{
          '& .MuiDrawer-paper': {
            width: isMobile ? DRAWER_WIDTH : (sidebarCollapsed ? COLLAPSED_WIDTH : DRAWER_WIDTH),
            backgroundColor: '#0f172a',
            borderRight: 'none',
            overflowX: 'hidden',
            transition: theme.transitions.create('width', {
              easing: theme.transitions.easing.sharp,
              duration: theme.transitions.duration.shorter,
            }),
          },
        }}
      >
        {drawerContent}
      </Drawer>
    </Box>
  );
};

export default Sidebar;
