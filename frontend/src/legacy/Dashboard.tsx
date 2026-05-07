import React, { useState, useEffect } from "react";
import {
  Box, Paper, Typography, Grid, Card, CardContent, CircularProgress,
} from "@mui/material";
import api from "../services/api";

interface DashboardStats {
  tenders: number;
  estimates: number;
  active_ssr_versions: number;
  tenants?: number;
}

const Dashboard: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const res = await api.get("/v1/analytics/dashboard/");
        if (res.data?.success) {
          setStats(res.data.data);
        }
      } catch (err: any) {
        console.error("Dashboard fetch failed:", err);
        setError("Failed to load dashboard data");
      } finally {
        setLoading(false);
      }
    };
    fetchStats();
  }, []);

  const cards = stats
    ? [
        { label: "Active SSR Versions", value: String(stats.active_ssr_versions ?? 0) },
        { label: "Draft Estimates", value: String(stats.estimates ?? 0) },
        { label: "Active Tenders", value: String(stats.tenders ?? 0) },
        { label: "Tenants", value: stats.tenants ? String(stats.tenants) : "—" },
      ]
    : [
        { label: "Active SSR Versions", value: "—" },
        { label: "Draft Estimates", value: "—" },
        { label: "Active Tenders", value: "—" },
        { label: "Tenants", value: "—" },
      ];

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight={400}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom>Dashboard</Typography>
      {error && (
        <Typography color="error" gutterBottom>{error}</Typography>
      )}
      <Grid container spacing={3}>
        {cards.map((s) => (
          <Grid item xs={12} sm={6} md={3} key={s.label}>
            <Card>
              <CardContent>
                <Typography color="textSecondary" gutterBottom>{s.label}</Typography>
                <Typography variant="h4">{s.value}</Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
};

export default Dashboard;
