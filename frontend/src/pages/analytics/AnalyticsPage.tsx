import React from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  LinearProgress,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
} from '@mui/material';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line } from 'recharts';
import { useQuery } from '@tanstack/react-query';
import { analyticsApi } from '../../services/analyticsApi';
import PageHeader from '../../components/common/PageHeader';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';

const AnalyticsPage: React.FC = () => {
  const [rateCategory, setRateCategory] = React.useState('');

  const { data: stats, isLoading: statsLoading, isError: statsError, refetch } = useQuery({
    queryKey: ['dashboard-stats'],
    queryFn: () => analyticsApi.getDashboardStats(),
  });

  const { data: budgetData, isLoading: budgetLoading } = useQuery({
    queryKey: ['budget-vs-actual'],
    queryFn: () => analyticsApi.getBudgetVsActual(),
  });

  const { data: rateTrends, isLoading: trendsLoading } = useQuery({
    queryKey: ['rate-trends', rateCategory],
    queryFn: () => analyticsApi.getRateTrends(rateCategory || undefined),
  });

  if (statsLoading) return <LoadingState />;
  if (statsError) return <ErrorState onRetry={() => refetch()} />;

  return (
    <Box>
      <PageHeader
        title="Analytics"
        subtitle="Budget analysis, rate trends, and project performance metrics"
      />

      <Grid container spacing={2} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Tenders</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.tenders ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Estimates</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.estimates ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Active SSR Versions</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.active_ssr_versions ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Card variant="outlined">
            <CardContent sx={{ py: 2, '&:last-child': { pb: 2 } }}>
              <Typography variant="caption" color="text.secondary">Organizations</Typography>
              <Typography variant="h4" fontWeight={700}>{stats?.tenants ?? 0}</Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Grid container spacing={2}>
        <Grid item xs={12} md={6}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Budget vs Actual</Typography>
              {budgetLoading ? (
                <LinearProgress />
              ) : budgetData && budgetData.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={budgetData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="project_name" tick={{ fontSize: 11 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip />
                    <Legend />
                    <Bar dataKey="budget" fill="#1565c0" name="Budget" />
                    <Bar dataKey="actual" fill="#2e7d32" name="Actual" />
                  </BarChart>
                </ResponsiveContainer>
              ) : (
                <Typography variant="body2" color="text.secondary" sx={{ py: 4, textAlign: 'center' }}>
                  No budget data available
                </Typography>
              )}
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={6}>
          <Card variant="outlined">
            <CardContent>
              <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
                <Typography variant="subtitle2">SSR Rate Trends</Typography>
                <FormControl size="small" sx={{ minWidth: 150 }}>
                  <InputLabel>Category</InputLabel>
                  <Select
                    value={rateCategory}
                    label="Category"
                    onChange={(e) => setRateCategory(e.target.value)}
                  >
                    <MenuItem value="">All</MenuItem>
                    <MenuItem value="Civil">Civil</MenuItem>
                    <MenuItem value="Electrical">Electrical</MenuItem>
                    <MenuItem value="Plumbing">Plumbing</MenuItem>
                  </Select>
                </FormControl>
              </Box>
              {trendsLoading ? (
                <LinearProgress />
              ) : rateTrends && rateTrends.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={rateTrends}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="year" tick={{ fontSize: 11 }} />
                    <YAxis tick={{ fontSize: 11 }} />
                    <Tooltip />
                    <Legend />
                    <Line type="monotone" dataKey="avg_rate" stroke="#1565c0" name="Avg Rate" />
                    <Line type="monotone" dataKey="growth_pct" stroke="#ef6c00" name="Growth %" />
                  </LineChart>
                </ResponsiveContainer>
              ) : (
                <Typography variant="body2" color="text.secondary" sx={{ py: 4, textAlign: 'center' }}>
                  No rate trend data available
                </Typography>
              )}
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default AnalyticsPage;
