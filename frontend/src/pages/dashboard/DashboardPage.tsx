import React from 'react';
import { 
  Box, 
  Grid, 
  Card, 
  CardContent, 
  Typography, 
  Button, 
  Stack, 
  alpha, 
  useTheme, 
  Divider, 
  Avatar,
  List,
  ListItemButton,
  ListItemIcon,
  ListItemText,
} from '@mui/material';
import {
  GavelOutlined as TenderIcon,
  CalculateOutlined as EstimateIcon,
  LayersOutlined as SSRIcon,
  BusinessOutlined as BusinessIcon,
  ArrowForward as ArrowIcon,
  Add as AddIcon,
  NotificationsOutlined as ActivityIcon,
  TrendingUp as TrendUpIcon,
  AccountTreeOutlined as WorkflowIcon,
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { useNavigate } from 'react-router-dom';
import { 
  AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  BarChart, Bar, Cell, Legend
} from 'recharts';
import { analyticsApi } from '../../services/analyticsApi';
import PageHeader from '../../components/common/PageHeader';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';

const StatCard: React.FC<{
  title: string;
  value: string | number;
  icon: React.ReactElement;
  color: string;
  trend?: string;
}> = ({ title, value, icon, color, trend }) => (
  <Card sx={{ border: 'none', boxShadow: (theme) => theme.shadows[2], borderRadius: 4 }}>
    <CardContent sx={{ p: 3 }}>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
        <Box sx={{ 
          width: 48, 
          height: 48, 
          borderRadius: 3, 
          backgroundColor: alpha(color, 0.1), 
          color: color,
          display: 'flex', 
          alignItems: 'center', 
          justifyContent: 'center' 
        }}>
          {icon}
        </Box>
        {trend && (
          <Box sx={{ 
            display: 'flex', 
            alignItems: 'center', 
            height: 24, 
            px: 1, 
            borderRadius: 1, 
            backgroundColor: alpha('#10b981', 0.1), 
            color: '#10b981' 
          }}>
            <TrendUpIcon sx={{ fontSize: 14, mr: 0.5 }} />
            <Typography variant="caption" sx={{ fontWeight: 700 }}>{trend}</Typography>
          </Box>
        )}
      </Box>
      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 600, textTransform: 'uppercase', letterSpacing: '0.05em' }}>
        {title}
      </Typography>
      <Typography variant="h4" sx={{ fontWeight: 800, mt: 0.5 }}>
        {value}
      </Typography>
    </CardContent>
  </Card>
);

const DashboardPage: React.FC = () => {
  const theme = useTheme();
  const navigate = useNavigate();
  const { data: stats, isLoading, isError, refetch } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: analyticsApi.getDashboardStats,
  });

  if (isLoading) return <LoadingState />;
  if (isError) return <ErrorState onRetry={refetch} />;

  // Mock data for Recharts
  const chartData = [
    { name: 'Jan', value: 400 },
    { name: 'Feb', value: 300 },
    { name: 'Mar', value: 600 },
    { name: 'Apr', value: 800 },
    { name: 'May', value: 500 },
    { name: 'Jun', value: 900 },
  ];

  const budgetData = [
    { name: 'Project A', budget: 4000, actual: 2400 },
    { name: 'Project B', budget: 3000, actual: 1398 },
    { name: 'Project C', budget: 2000, actual: 9800 },
    { name: 'Project D', budget: 2780, actual: 3908 },
    { name: 'Project E', budget: 1890, actual: 4800 },
  ];

  return (
    <Box>
      <PageHeader
        title="Command Center"
        subtitle="Infrastructure governance and operational intelligence dashboard"
        actions={
          <Button 
            variant="contained" 
            startIcon={<AddIcon />} 
            onClick={() => navigate('/estimates/create')}
            sx={{ borderRadius: 2 }}
          >
            New Estimate
          </Button>
        }
      />

      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Active Tenders" value={stats?.tenders ?? 0} icon={<TenderIcon />} color="#2563eb" trend="+12%" />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Project Estimates" value={stats?.estimates ?? 0} icon={<EstimateIcon />} color="#8b5cf6" trend="+5%" />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="SSR Versions" value={stats?.active_ssr_versions ?? 0} icon={<SSRIcon />} color="#0ea5e9" />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Organizations" value={stats?.tenants ?? 0} icon={<BusinessIcon />} color="#10b981" />
        </Grid>
      </Grid>

      <Grid container spacing={3}>
        <Grid item xs={12} lg={8}>
          <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2], mb: 3 }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <Typography variant="h6" sx={{ fontWeight: 800 }}>Financial Trends</Typography>
              <Typography variant="caption" color="text.secondary">Estimates Volume (FY 2024)</Typography>
            </Box>
            <CardContent sx={{ height: 300, pt: 3 }}>
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={chartData}>
                  <defs>
                    <linearGradient id="colorVal" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor={theme.palette.primary.main} stopOpacity={0.3}/>
                      <stop offset="95%" stopColor={theme.palette.primary.main} stopOpacity={0}/>
                    </linearGradient>
                  </defs>
                  <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                  <YAxis hide />
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f1f5f9" />
                  <Tooltip 
                    contentStyle={{ borderRadius: 8, border: 'none', boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }}
                  />
                  <Area type="monotone" dataKey="value" stroke={theme.palette.primary.main} strokeWidth={3} fillOpacity={1} fill="url(#colorVal)" />
                </AreaChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>

          <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0' }}>
              <Typography variant="h6" sx={{ fontWeight: 800 }}>Budget Allocation</Typography>
            </Box>
            <CardContent sx={{ height: 300, pt: 3 }}>
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={budgetData}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f1f5f9" />
                  <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                  <YAxis axisLine={false} tickLine={false} tick={{ fontSize: 12, fill: '#64748b' }} />
                  <Tooltip contentStyle={{ borderRadius: 8, border: 'none', boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }} />
                  <Bar dataKey="budget" fill={theme.palette.primary.main} radius={[4, 4, 0, 0]} />
                  <Bar dataKey="actual" fill={theme.palette.secondary.main} radius={[4, 4, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} lg={4}>
          <Stack spacing={3}>
            <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
              <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0' }}>
                <Typography variant="h6" sx={{ fontWeight: 800 }}>Quick Actions</Typography>
              </Box>
              <CardContent sx={{ p: 2 }}>
                {[
                  { label: 'Ingest New SSR', icon: <SSRIcon />, path: '/ssr/upload', color: '#0ea5e9' },
                  { label: 'Create Estimate', icon: <EstimateIcon />, path: '/estimates/create', color: '#8b5cf6' },
                  { label: 'Manage Tenders', icon: <TenderIcon />, path: '/tenders', color: '#2563eb' },
                  { label: 'Workflows', icon: <WorkflowIcon />, path: '/workflow', color: '#10b981' },
                ].map((action) => (
                  <ListItemButton
                    key={action.path}
                    onClick={() => navigate(action.path)}
                    sx={{ borderRadius: 2, mb: 1, py: 1.5 }}
                  >
                    <ListItemIcon sx={{ minWidth: 40, color: action.color }}>{action.icon}</ListItemIcon>
                    <ListItemText primary={action.label} primaryTypographyProps={{ variant: 'body2', fontWeight: 600 }} />
                    <ArrowIcon sx={{ fontSize: 16, color: 'text.disabled' }} />
                  </ListItemButton>
                ))}
              </CardContent>
            </Card>

            <Card sx={{ borderRadius: 4, border: 'none', boxShadow: (theme) => theme.shadows[2] }}>
              <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <Typography variant="h6" sx={{ fontWeight: 800 }}>Recent Activity</Typography>
                <ActivityIcon sx={{ fontSize: 20, color: 'text.secondary' }} />
              </Box>
              <CardContent sx={{ p: 0 }}>
                <List sx={{ p: 0 }}>
                  {[
                    { user: 'Abhay', action: 'Uploaded PWD Garden SSR', time: '10m ago' },
                    { user: 'System', action: 'Sync to DuckDB completed', time: '1h ago' },
                    { user: 'Reviewer', action: 'Approved Estimate #412', time: '2h ago' },
                    { user: 'Admin', action: 'New organization added', time: '5h ago' },
                  ].map((act, i) => (
                    <Box key={i}>
                      <Box sx={{ px: 3, py: 2, display: 'flex', gap: 2, alignItems: 'center' }}>
                        <Avatar sx={{ width: 32, height: 32, fontSize: '0.8rem', bgcolor: 'primary.main' }}>{act.user[0]}</Avatar>
                        <Box sx={{ flexGrow: 1 }}>
                          <Typography variant="body2" sx={{ fontWeight: 600 }}>{act.user}</Typography>
                          <Typography variant="caption" color="text.secondary">{act.action}</Typography>
                        </Box>
                        <Typography variant="caption" color="text.disabled">{act.time}</Typography>
                      </Box>
                      {i < 3 && <Divider sx={{ mx: 3 }} />}
                    </Box>
                  ))}
                </List>
                <Box sx={{ p: 2, textAlign: 'center' }}>
                  <Button size="small" sx={{ fontWeight: 700 }}>View All Activity</Button>
                </Box>
              </CardContent>
            </Card>
          </Stack>
        </Grid>
      </Grid>
    </Box>
  );
};

export default DashboardPage;
