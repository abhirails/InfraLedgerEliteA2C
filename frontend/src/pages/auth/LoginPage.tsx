import React, { useState } from 'react';
import {
  Typography,
  TextField,
  Button,
  Box,
  Alert,
  CircularProgress,
  Paper,
  Stack,
  alpha,
  useTheme,
  IconButton,
  InputAdornment,
} from '@mui/material';
import { 
  Visibility, 
  VisibilityOff, 
  AccountBalance as Logo,
  LockOutlined as LockIcon,
  PersonOutline as UserIcon,
} from '@mui/icons-material';
import { useNavigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../../stores/authStore';

const LoginPage: React.FC = () => {
  const theme = useTheme();
  const navigate = useNavigate();
  const location = useLocation();
  const { login } = useAuthStore();
  
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const from = (location.state as { from?: { pathname: string } })?.from?.pathname || '/dashboard';

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await login(username, password);
      navigate(from, { replace: true });
    } catch (err: unknown) {
      const axiosErr = err as { response?: { data?: { detail?: string; error?: string } } };
      setError(axiosErr?.response?.data?.detail || axiosErr?.response?.data?.error || 'Invalid credentials');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ display: 'flex', minHeight: '100vh', backgroundColor: '#f8fafc' }}>
      {/* Left Side: Branding / Info */}
      <Box 
        sx={{ 
          flex: 1, 
          display: { xs: 'none', lg: 'flex' }, 
          flexDirection: 'column',
          justifyContent: 'center',
          alignItems: 'center',
          background: 'linear-gradient(135deg, #0f172a 0%, #1e293b 100%)',
          color: 'white',
          p: 8,
          position: 'relative',
          overflow: 'hidden'
        }}
      >
        {/* Abstract Background Elements */}
        <Box sx={{ position: 'absolute', top: -100, right: -100, width: 400, height: 400, borderRadius: '50%', backgroundColor: alpha('#2563eb', 0.1) }} />
        <Box sx={{ position: 'absolute', bottom: -50, left: -50, width: 300, height: 300, borderRadius: '50%', backgroundColor: alpha('#6366f1', 0.1) }} />
        
        <Box sx={{ position: 'relative', zIndex: 1, maxWidth: 500 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 4 }}>
            <Box sx={{ p: 1.5, borderRadius: 2, backgroundColor: 'primary.main', boxShadow: '0 0 20px rgba(37,99,235,0.4)' }}>
              <Logo sx={{ fontSize: 40 }} />
            </Box>
            <Typography variant="h3" sx={{ fontWeight: 900, letterSpacing: '-0.03em' }}>InfraLedger</Typography>
          </Box>
          <Typography variant="h4" sx={{ fontWeight: 700, mb: 2, lineHeight: 1.2 }}>Engineering Governance for the Modern World.</Typography>
          <Typography variant="body1" sx={{ color: 'rgba(255,255,255,0.6)', mb: 6, lineHeight: 1.6 }}>
            Consolidating Public Works datasets into verifiable, audit-ready intelligence. Standardize your Schedule of Rates, automate estimate creation, and govern your tenders with cryptographic integrity.
          </Typography>
          
          <Stack spacing={3}>
            {[
              'Layout-Aware PDF Ingestion (A2C)',
              'Multi-Tenant Estimate Governance',
              'Comparative Bid Evaluation',
              'Automated RA Bill Generation'
            ].map((feature) => (
              <Box key={feature} sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                <Box sx={{ width: 8, height: 8, borderRadius: '50%', backgroundColor: 'primary.main' }} />
                <Typography variant="subtitle2" sx={{ fontWeight: 600 }}>{feature}</Typography>
              </Box>
            ))}
          </Stack>
        </Box>
        
        <Box sx={{ position: 'absolute', bottom: 40, left: 40, right: 40, display: 'flex', justifyContent: 'space-between' }}>
          <Typography variant="caption" sx={{ color: 'rgba(255,255,255,0.4)' }}>© 2026 InfraLedger Elite A2C</Typography>
          <Typography variant="caption" sx={{ color: 'rgba(255,255,255,0.4)' }}>v3.1 Production</Typography>
        </Box>
      </Box>

      {/* Right Side: Login Form */}
      <Box 
        sx={{ 
          width: { xs: '100%', lg: 600 }, 
          display: 'flex', 
          flexDirection: 'column',
          justifyContent: 'center',
          p: { xs: 4, md: 10 },
          backgroundColor: 'white'
        }}
      >
        <Box sx={{ maxWidth: 400, mx: 'auto', width: '100%' }}>
          <Box sx={{ mb: 6 }}>
            <Typography variant="h4" sx={{ fontWeight: 800, color: '#0f172a', mb: 1, letterSpacing: '-0.02em' }}>Welcome Back</Typography>
            <Typography variant="body2" color="text.secondary">Enter your credentials to access the ERP dashboard</Typography>
          </Box>

          {error && (
            <Alert severity="error" sx={{ mb: 4, borderRadius: 2 }}>
              {error}
            </Alert>
          )}

          <form onSubmit={handleSubmit}>
            <Stack spacing={3}>
              <Box>
                <Typography variant="caption" sx={{ fontWeight: 700, mb: 1, display: 'block', color: 'slate.500', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                  Username
                </Typography>
                <TextField
                  fullWidth
                  placeholder="admin@organization.gov"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  autoFocus
                  required
                  InputProps={{
                    startAdornment: (
                      <InputAdornment position="start">
                        <UserIcon sx={{ color: 'text.disabled', fontSize: 20 }} />
                      </InputAdornment>
                    ),
                  }}
                />
              </Box>

              <Box>
                <Typography variant="caption" sx={{ fontWeight: 700, mb: 1, display: 'block', color: 'slate.500', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                  Password
                </Typography>
                <TextField
                  fullWidth
                  type={showPassword ? 'text' : 'password'}
                  placeholder="••••••••"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                  InputProps={{
                    startAdornment: (
                      <InputAdornment position="start">
                        <LockIcon sx={{ color: 'text.disabled', fontSize: 20 }} />
                      </InputAdornment>
                    ),
                    endAdornment: (
                      <InputAdornment position="end">
                        <IconButton size="small" onClick={() => setShowPassword(!showPassword)}>
                          {showPassword ? <VisibilityOff fontSize="small" /> : <Visibility fontSize="small" />}
                        </IconButton>
                      </InputAdornment>
                    )
                  }}
                />
              </Box>

              <Box sx={{ display: 'flex', justifyContent: 'flex-end' }}>
                <Button variant="text" size="small" sx={{ color: 'primary.main', fontWeight: 600 }}>Forgot Password?</Button>
              </Box>

              <Button
                type="submit"
                fullWidth
                variant="contained"
                size="large"
                disabled={loading}
                sx={{ 
                  py: 1.5, 
                  fontSize: '1rem', 
                  fontWeight: 700, 
                  borderRadius: 2.5,
                  boxShadow: '0 10px 15px -3px rgba(37,99,235,0.3)',
                  mt: 2
                }}
              >
                {loading ? <CircularProgress size={24} color="inherit" /> : 'Sign into Dashboard'}
              </Button>
            </Stack>
          </form>

          <Box sx={{ mt: 8, textAlign: 'center' }}>
            <Typography variant="caption" color="text.secondary">
              Problems logging in? Contact your administrator or <Button variant="text" size="small" sx={{ fontWeight: 700, p: 0, minWidth: 0, ml: 0.5 }}>Support</Button>
            </Typography>
          </Box>
        </Box>
      </Box>
    </Box>
  );
};

export default LoginPage;
