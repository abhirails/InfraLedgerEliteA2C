# Frontend Code Index

Generated: 2026-05-06 19:36:01
Project root: `/home/abhay/ZAI/Z3.1`
Files indexed: `96`

---

## File List

- `frontend/.env.example`
- `frontend/index.html`
- `frontend/package.json`
- `frontend/src/App.tsx`
- `frontend/src/components/common/ConfirmDialog.tsx`
- `frontend/src/components/common/DataTable.tsx`
- `frontend/src/components/common/EmptyState.tsx`
- `frontend/src/components/common/ErrorState.tsx`
- `frontend/src/components/common/LoadingState.tsx`
- `frontend/src/components/common/PageHeader.tsx`
- `frontend/src/components/common/StatusChip.tsx`
- `frontend/src/components/copilot/CoPilotWidget.tsx`
- `frontend/src/components/layout/Sidebar.tsx`
- `frontend/src/components/layout/Topbar.tsx`
- `frontend/src/components/layout/WorkspaceShell.tsx`
- `frontend/src/components/ssr/ExcelWorkspace.tsx`
- `frontend/src/components/ssr/ExplorerToolbar.tsx`
- `frontend/src/components/ssr/IngestionMonitor.tsx`
- `frontend/src/components/ssr/PDFMarkdownPanel.tsx`
- `frontend/src/components/ssr/PDFOriginalPanel.tsx`
- `frontend/src/components/ssr/PDFPageNavigator.tsx`
- `frontend/src/components/ssr/PDFWorkspace.tsx`
- `frontend/src/index.css`
- `frontend/src/layouts/AuthLayout.tsx`
- `frontend/src/layouts/MainLayout.tsx`
- `frontend/src/legacy/Billing/MeasurementBookCreator.tsx`
- `frontend/src/legacy/CoPilot/CoPilotWidget.tsx`
- `frontend/src/legacy/Dashboard.tsx`
- `frontend/src/legacy/EstimateWizard/EstimateWizard.tsx`
- `frontend/src/legacy/EstimateWizard/Step1BasicInfo.tsx`
- `frontend/src/legacy/EstimateWizard/Step2SSRSelection.tsx`
- `frontend/src/legacy/EstimateWizard/Step3BOQBuilder.tsx`
- `frontend/src/legacy/EstimateWizard/Step4Review.tsx`
- `frontend/src/legacy/Layout.tsx`
- `frontend/src/legacy/SSR/SSRVersionDetails.tsx`
- `frontend/src/legacy/SSR/SSRVersionManager.tsx`
- `frontend/src/legacy/SSRExplorer/ExcelSheetView.tsx`
- `frontend/src/legacy/SSRExplorer/PDFPageView.tsx`
- `frontend/src/legacy/SSRExplorer/SearchResults.tsx`
- `frontend/src/legacy/SSRExplorer/SourceFileList.tsx`
- `frontend/src/legacy/SSRExplorer/SSRExplorer.tsx`
- `frontend/src/legacy/Workflow/ApprovalDashboard.tsx`
- `frontend/src/main.tsx`
- `frontend/src/pages/analytics/AnalyticsPage.tsx`
- `frontend/src/pages/auth/LoginPage.tsx`
- `frontend/src/pages/billing/MeasurementBookPage.tsx`
- `frontend/src/pages/billing/RABillPage.tsx`
- `frontend/src/pages/dashboard/DashboardPage.tsx`
- `frontend/src/pages/documents/DocumentsPage.tsx`
- `frontend/src/pages/estimates/EstimateDetailPage.tsx`
- `frontend/src/pages/estimates/EstimateListPage.tsx`
- `frontend/src/pages/estimates/EstimateWizardPage.tsx`
- `frontend/src/pages/PlaceholderPage.tsx`
- `frontend/src/pages/ssr/SSRExplorerPage.tsx`
- `frontend/src/pages/ssr/SSRExtractedTablesPage.tsx`
- `frontend/src/pages/ssr/SSRFileDatasetPage.tsx`
- `frontend/src/pages/ssr/SSRReviewPage.tsx`
- `frontend/src/pages/ssr/SSRUploadPage.tsx`
- `frontend/src/pages/ssr/SSRVersionManagerPage.tsx`
- `frontend/src/pages/tenders/BidEvaluationPage.tsx`
- `frontend/src/pages/tenders/TenderDetailPage.tsx`
- `frontend/src/pages/tenders/TenderListPage.tsx`
- `frontend/src/pages/workflow/ApprovalDashboardPage.tsx`
- `frontend/src/routes/AppRoutes.tsx`
- `frontend/src/routes/ProtectedRoute.tsx`
- `frontend/src/services/aiApi.ts`
- `frontend/src/services/analyticsApi.ts`
- `frontend/src/services/api.ts`
- `frontend/src/services/apiClient.ts`
- `frontend/src/services/authApi.ts`
- `frontend/src/services/billingApi.ts`
- `frontend/src/services/documentApi.ts`
- `frontend/src/services/estimateApi.ts`
- `frontend/src/services/ssrApi.ts`
- `frontend/src/services/tenderApi.ts`
- `frontend/src/services/workflowApi.ts`
- `frontend/src/stores/authStore.ts`
- `frontend/src/stores/tenantStore.ts`
- `frontend/src/stores/uiStore.ts`
- `frontend/src/theme.ts`
- `frontend/src/types/ai.ts`
- `frontend/src/types/analytics.ts`
- `frontend/src/types/api.ts`
- `frontend/src/types/auth.ts`
- `frontend/src/types/billing.ts`
- `frontend/src/types/estimate.ts`
- `frontend/src/types/estimator.ts`
- `frontend/src/types/ssr.ts`
- `frontend/src/types/tender.ts`
- `frontend/src/types/workflow.ts`
- `frontend/src/vite-env.d.ts`
- `frontend/tsconfig.json`
- `frontend/tsconfig.node.json`
- `frontend/vite.config.d.ts`
- `frontend/vite.config.js`
- `frontend/vite.config.ts`

---

## Source Code

### File: `frontend/.env.example`

```text
# Backend API URL for Vite dev server proxy
# Docker:    http://localhost:8005  (default)
# Local:     http://localhost:8000
VITE_API_URL=http://localhost:8005

```

### File: `frontend/index.html`

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>InfraLedger Elite A2C</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>

```

### File: `frontend/package.json`

```json
{
  "name": "infraredger-elite-a2c",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0"
  },
  "dependencies": {
    "@emotion/react": "^11.11.4",
    "@emotion/styled": "^11.11.5",
    "@hookform/resolvers": "^3.3.4",
    "@mui/icons-material": "^5.15.14",
    "@mui/lab": "^5.0.0-alpha.170",
    "@mui/material": "^5.15.14",
    "@mui/x-date-pickers": "^7.3.1",
    "@tanstack/react-query": "^5.28.0",
    "@tanstack/react-table": "^8.15.0",
    "@tanstack/react-virtual": "^3.2.0",
    "axios": "^1.6.8",
    "dayjs": "^1.11.10",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-hook-form": "^7.51.1",
    "react-hot-toast": "^2.4.1",
    "react-markdown": "^10.1.0",
    "react-router-dom": "^6.22.3",
    "recharts": "^2.12.3",
    "remark-gfm": "^4.0.1",
    "zod": "^3.22.4",
    "zustand": "^4.5.2"
  },
  "devDependencies": {
    "@types/node": "^20.12.2",
    "@types/react": "^18.2.67",
    "@types/react-dom": "^18.2.22",
    "@typescript-eslint/eslint-plugin": "^7.3.1",
    "@typescript-eslint/parser": "^7.3.1",
    "@vitejs/plugin-react": "^4.2.1",
    "eslint": "^8.57.0",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.6",
    "typescript": "^5.4.3",
    "vite": "^5.2.6"
  }
}

```

### File: `frontend/src/App.tsx`

```tsx
import React, { useEffect } from 'react';
import { BrowserRouter } from 'react-router-dom';
import { ThemeProvider, CssBaseline } from '@mui/material';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { Toaster } from 'react-hot-toast';
import { theme } from './theme';
import AppRoutes from './routes/AppRoutes';
import { useAuthStore } from './stores/authStore';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchOnWindowFocus: false,
      retry: 1,
    },
  },
});

const App: React.FC = () => {
  const { initialize } = useAuthStore();

  useEffect(() => {
    initialize();
  }, [initialize]);

  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider theme={theme}>
        <CssBaseline />
        <BrowserRouter future={{ v7_relativeSplatPath: true, v7_startTransition: true }}>
          <AppRoutes />
        </BrowserRouter>
        <Toaster
          position="top-right"
          toastOptions={{
            style: {
              fontSize: '0.8125rem',
              fontWeight: 600,
              borderRadius: '12px',
              padding: '12px 16px',
              boxShadow: '0 10px 15px -3px rgba(0,0,0,0.1)',
            },
          }}
        />
      </ThemeProvider>
    </QueryClientProvider>
  );
};

export default App;

```

### File: `frontend/src/components/common/ConfirmDialog.tsx`

```tsx
import React from 'react';
import {
  Dialog,
  DialogTitle,
  DialogContent,
  DialogContentText,
  DialogActions,
  Button,
} from '@mui/material';

interface ConfirmDialogProps {
  open: boolean;
  title: string;
  message: string;
  confirmLabel?: string;
  cancelLabel?: string;
  confirmColor?: 'primary' | 'error' | 'warning';
  onConfirm: () => void;
  onCancel: () => void;
}

const ConfirmDialog: React.FC<ConfirmDialogProps> = ({
  open,
  title,
  message,
  confirmLabel = 'Confirm',
  cancelLabel = 'Cancel',
  confirmColor = 'primary',
  onConfirm,
  onCancel,
}) => (
  <Dialog open={open} onClose={onCancel} maxWidth="xs" fullWidth>
    <DialogTitle>{title}</DialogTitle>
    <DialogContent>
      <DialogContentText>{message}</DialogContentText>
    </DialogContent>
    <DialogActions>
      <Button onClick={onCancel}>{cancelLabel}</Button>
      <Button onClick={onConfirm} color={confirmColor} variant="contained">
        {confirmLabel}
      </Button>
    </DialogActions>
  </Dialog>
);

export default ConfirmDialog;

```

### File: `frontend/src/components/common/DataTable.tsx`

```tsx
import React from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TableSortLabel,
  Paper,
  Box,
  TablePagination,
  Typography,
} from '@mui/material';

interface Column<T> {
  id: string;
  label: React.ReactNode;
  minWidth?: number;
  width?: number;
  align?: 'left' | 'right' | 'center';
  sortable?: boolean;
  render?: (row: T) => React.ReactNode;
}

interface DataTableProps<T> {
  columns: Column<T>[];
  data: T[];
  keyExtractor: (row: T) => string | number;
  totalCount?: number;
  page?: number;
  rowsPerPage?: number;
  onPageChange?: (page: number) => void;
  onRowsPerPageChange?: (rowsPerPage: number) => void;
  orderBy?: string;
  orderDirection?: 'asc' | 'desc';
  onSort?: (field: string) => void;
  onRowClick?: (row: T) => void;
  dense?: boolean;
  loading?: boolean;
  emptyMessage?: string;
}

function DataTable<T>({
  columns,
  data,
  keyExtractor,
  totalCount,
  page = 0,
  rowsPerPage = 50,
  onPageChange,
  onRowsPerPageChange,
  orderBy,
  orderDirection = 'asc',
  onSort,
  onRowClick,
  dense = true,
  loading,
  emptyMessage = 'No data available',
}: DataTableProps<T>) {
  const count = totalCount ?? data.length;

  return (
    <Paper variant="outlined">
      <TableContainer>
        <Table size={dense ? 'small' : 'medium'}>
          <TableHead>
            <TableRow>
              {columns.map((col) => (
                <TableCell
                  key={col.id}
                  align={col.align || 'left'}
                  style={{ minWidth: col.minWidth, width: col.width }}
                  sortDirection={orderBy === col.id ? orderDirection : false}
                >
                  {col.sortable && onSort ? (
                    <TableSortLabel
                      active={orderBy === col.id}
                      direction={orderBy === col.id ? orderDirection : 'asc'}
                      onClick={() => onSort(col.id)}
                    >
                      {col.label}
                    </TableSortLabel>
                  ) : (
                    col.label
                  )}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {loading ? (
              <TableRow>
                <TableCell colSpan={columns.length} align="center" sx={{ py: 4 }}>
                  Loading...
                </TableCell>
              </TableRow>
            ) : data.length === 0 ? (
              <TableRow>
                <TableCell colSpan={columns.length} align="center" sx={{ py: 4 }}>
                  <Typography variant="body2" color="text.secondary">
                    {emptyMessage}
                  </Typography>
                </TableCell>
              </TableRow>
            ) : (
              data.map((row) => (
                <TableRow
                  key={keyExtractor(row)}
                  hover={!!onRowClick}
                  onClick={() => onRowClick?.(row)}
                  sx={{ cursor: onRowClick ? 'pointer' : 'default' }}
                >
                  {columns.map((col) => (
                    <TableCell key={col.id} align={col.align || 'left'}>
                      {col.render
                        ? col.render(row)
                        : ((row as any)[col.id] as React.ReactNode) ?? ''}
                    </TableCell>
                  ))}
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </TableContainer>
      {onPageChange && (
        <TablePagination
          component="div"
          count={count}
          page={page}
          onPageChange={(_, p) => onPageChange(p)}
          rowsPerPage={rowsPerPage}
          onRowsPerPageChange={(e) =>
            onRowsPerPageChange?.(parseInt(e.target.value, 10))
          }
          rowsPerPageOptions={[25, 50, 100]}
        />
      )}
    </Paper>
  );
}

export default DataTable;

```

### File: `frontend/src/components/common/EmptyState.tsx`

```tsx
import React from 'react';
import { Box, Typography, Button } from '@mui/material';
import InboxIcon from '@mui/icons-material/Inbox';

interface EmptyStateProps {
  title?: string;
  description?: string;
  actionLabel?: string;
  onAction?: () => void;
}

const EmptyState: React.FC<EmptyStateProps> = ({
  title = 'No Data',
  description = 'There is nothing to display here yet.',
  actionLabel,
  onAction,
}) => (
  <Box
    sx={{
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      py: 8,
      px: 4,
    }}
  >
    <InboxIcon sx={{ fontSize: 64, color: 'text.disabled', mb: 2 }} />
    <Typography variant="h6" color="text.secondary" gutterBottom>
      {title}
    </Typography>
    <Typography variant="body2" color="text.disabled" sx={{ mb: 3, maxWidth: 400, textAlign: 'center' }}>
      {description}
    </Typography>
    {actionLabel && onAction && (
      <Button variant="contained" onClick={onAction}>
        {actionLabel}
      </Button>
    )}
  </Box>
);

export default EmptyState;

```

### File: `frontend/src/components/common/ErrorState.tsx`

```tsx
import React from 'react';
import { Box, Typography, Button, Paper, alpha } from '@mui/material';
import { ErrorOutline as ErrorIcon, Refresh as RefreshIcon } from '@mui/icons-material';

interface ErrorStateProps {
  message?: string;
  onRetry?: () => void;
  fullScreen?: boolean;
}

const ErrorState: React.FC<ErrorStateProps> = ({ 
  message = 'An unexpected error occurred while loading data.', 
  onRetry,
  fullScreen = false
}) => {
  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: fullScreen ? '100vh' : '100%',
        width: '100%',
        p: 4,
        textAlign: 'center',
        backgroundColor: fullScreen ? 'background.default' : 'transparent',
      }}
    >
      <Paper
        elevation={0}
        sx={{
          p: 6,
          maxWidth: 500,
          borderRadius: 4,
          border: '1px solid',
          borderColor: 'error.light',
          backgroundColor: alpha('#ef4444', 0.02),
        }}
      >
        <ErrorIcon sx={{ fontSize: 48, color: 'error.main', mb: 2 }} />
        <Typography variant="h6" gutterBottom sx={{ fontWeight: 800 }}>
          System Error
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mb: 4, lineHeight: 1.6 }}>
          {message}
        </Typography>
        {onRetry && (
          <Button
            variant="contained"
            color="primary"
            startIcon={<RefreshIcon />}
            onClick={onRetry}
            sx={{ px: 4 }}
          >
            Retry Request
          </Button>
        )}
      </Paper>
    </Box>
  );
};

export default ErrorState;

```

### File: `frontend/src/components/common/LoadingState.tsx`

```tsx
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

```

### File: `frontend/src/components/common/PageHeader.tsx`

```tsx
import React from 'react';
import { Box, Typography, Breadcrumbs as MuiBreadcrumbs, Link } from '@mui/material';
import NavigateNextIcon from '@mui/icons-material/NavigateNext';
import { Link as RouterLink } from 'react-router-dom';

interface PageHeaderProps {
  title: string;
  subtitle?: string;
  breadcrumbs?: Array<{ label: string; href?: string }>;
  actions?: React.ReactNode;
}

const PageHeader: React.FC<PageHeaderProps> = ({
  title,
  subtitle,
  breadcrumbs,
  actions,
}) => {
  return (
    <Box sx={{ mb: 4 }}>
      {breadcrumbs && breadcrumbs.length > 0 && (
        <MuiBreadcrumbs
          separator={<NavigateNextIcon sx={{ fontSize: 14 }} />}
          sx={{ mb: 1, '& .MuiBreadcrumbs-separator': { mx: 0.5 } }}
        >
          {breadcrumbs.map((bc, i) => {
            const isLast = i === breadcrumbs.length - 1;
            return bc.href && !isLast ? (
              <Link
                key={i}
                component={RouterLink}
                to={bc.href}
                underline="hover"
                variant="caption"
                sx={{ color: 'text.secondary', fontWeight: 500 }}
              >
                {bc.label}
              </Link>
            ) : (
              <Typography
                key={i}
                variant="caption"
                sx={{ color: isLast ? 'text.primary' : 'text.secondary', fontWeight: isLast ? 600 : 500 }}
              >
                {bc.label}
              </Typography>
            );
          })}
        </MuiBreadcrumbs>
      )}
      <Box
        sx={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: 2
        }}
      >
        <Box>
          <Typography variant="h4" sx={{ fontWeight: 700, color: 'text.primary', letterSpacing: '-0.02em' }}>
            {title}
          </Typography>
          {subtitle && (
            <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5, maxWidth: 800 }}>
              {subtitle}
            </Typography>
          )}
        </Box>
        {actions && <Box sx={{ display: 'flex', gap: 1.5, alignItems: 'center' }}>{actions}</Box>}
      </Box>
    </Box>
  );
};

export default PageHeader;

```

### File: `frontend/src/components/common/StatusChip.tsx`

```tsx
import React from 'react';
import { Chip, alpha } from '@mui/material';

const STATUS_CONFIG: Record<string, { color: string; label?: string }> = {
  draft: { color: '#64748b', label: 'Draft' },
  pending: { color: '#f59e0b', label: 'Pending' },
  submitted: { color: '#0ea5e9', label: 'Submitted' },
  under_review: { color: '#8b5cf6', label: 'Under Review' },
  active: { color: '#10b981', label: 'Active' },
  approved: { color: '#10b981', label: 'Approved' },
  locked: { color: '#6366f1', label: 'Locked' },
  completed: { color: '#10b981', label: 'Completed' },
  rejected: { color: '#ef4444', label: 'Rejected' },
  failed: { color: '#ef4444', label: 'Failed' },
  cancelled: { color: '#94a3b8', label: 'Cancelled' },
  archived: { color: '#475569', label: 'Archived' },
  superseded: { color: '#d946ef', label: 'Superseded' },
  processing: { color: '#3b82f6', label: 'Processing' },
  published: { color: '#10b981', label: 'Published' },
  bidding: { color: '#3b82f6', label: 'Bidding' },
  evaluation: { color: '#f59e0b', label: 'Evaluation' },
  awarded: { color: '#10b981', label: 'Awarded' },
  paid: { color: '#10b981', label: 'Paid' },
  passed: { color: '#10b981', label: 'Passed' },
  checked: { color: '#3b82f6', label: 'Checked' },
  verified: { color: '#3b82f6', label: 'Verified' },
  promoted: { color: '#10b981', label: 'Promoted' },
  reviewed: { color: '#3b82f6', label: 'Reviewed' },
};

interface StatusChipProps {
  status: string;
  label?: string;
  size?: 'small' | 'medium';
}

const StatusChip: React.FC<StatusChipProps> = ({ status, label, size = 'small' }) => {
  const normalizedStatus = status?.toLowerCase() || 'unknown';
  const config = STATUS_CONFIG[normalizedStatus] || { color: '#94a3b8' };
  const displayLabel = label || config.label || normalizedStatus.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());

  return (
    <Chip
      label={displayLabel}
      size={size}
      sx={{
        backgroundColor: alpha(config.color, 0.1),
        color: config.color,
        border: `1px solid ${alpha(config.color, 0.2)}`,
        fontWeight: 700,
        fontSize: size === 'small' ? '0.625rem' : '0.75rem',
        textTransform: 'uppercase',
        letterSpacing: '0.025em',
        height: size === 'small' ? 22 : 28,
        '& .MuiChip-label': {
          px: 1,
        },
      }}
    />
  );
};

export default StatusChip;

```

### File: `frontend/src/components/copilot/CoPilotWidget.tsx`

```tsx
import React, { useState, useRef, useEffect } from 'react';
import {
  Drawer,
  Box,
  Typography,
  IconButton,
  TextField,
  Button,
  Paper,
  Chip,
  Avatar,
  Divider,
  CircularProgress,
} from '@mui/material';
import {
  Close as CloseIcon,
  Send as SendIcon,
  SmartToy as BotIcon,
  Person as UserIcon,
} from '@mui/icons-material';
import { useUIStore } from '../../stores/uiStore';
import { useAuthStore } from '../../stores/authStore';
import { aiApi } from '../../services/aiApi';
import type { AIMessage, AIConversation } from '../../types/ai';

interface ChatMessage {
  id: string;
  type: 'user' | 'assistant' | 'error';
  content: string;
  timestamp: Date;
}

const CoPilotWidget: React.FC = () => {
  const { copilotOpen, setCopilotOpen } = useUIStore();
  const { user } = useAuthStore();
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = async () => {
    const trimmed = input.trim();
    if (!trimmed || isLoading) return;

    const userMessage: ChatMessage = {
      id: `msg-${Date.now()}`,
      type: 'user',
      content: trimmed,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      if (!conversationId) {
        const conv = await aiApi.createConversation('general', 'Chat Session');
        setConversationId(conv.id);
      }

      const response = await aiApi.sendMessage(conversationId!, trimmed);

      const assistantMessage: ChatMessage = {
        id: `msg-${Date.now()}-resp`,
        type: response.message_type === 'error' ? 'error' : 'assistant',
        content: response.content,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error: unknown) {
      const err = error as { response?: { data?: { error?: string } } };
      const errMsg =
        err?.response?.data?.error ||
        (error instanceof Error ? error.message : 'AI service unavailable');

      if (errMsg.includes('budget') || errMsg.includes('limit')) {
        setMessages((prev) => [
          ...prev,
          {
            id: `msg-${Date.now()}-err`,
            type: 'error',
            content: 'Your organization has reached the daily AI usage limit. Please try again tomorrow or contact your administrator.',
            timestamp: new Date(),
          },
        ]);
      } else {
        setMessages((prev) => [
          ...prev,
          {
            id: `msg-${Date.now()}-err`,
            type: 'error',
            content: errMsg,
            timestamp: new Date(),
          },
        ]);
      }
    } finally {
      setIsLoading(false);
    }
  };

  const handleNewChat = () => {
    setMessages([]);
    setConversationId(null);
  };

  return (
    <Drawer
      anchor="right"
      open={copilotOpen}
      onClose={() => setCopilotOpen(false)}
      PaperProps={{
        sx: { width: 400, display: 'flex', flexDirection: 'column' },
      }}
    >
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          px: 2,
          py: 1,
          borderBottom: '1px solid',
          borderColor: 'divider',
        }}
      >
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <BotIcon color="primary" />
          <Typography variant="subtitle2">AI CoPilot</Typography>
        </Box>
        <Box>
          <Button size="small" onClick={handleNewChat}>
            New Chat
          </Button>
          <IconButton size="small" onClick={() => setCopilotOpen(false)}>
            <CloseIcon />
          </IconButton>
        </Box>
      </Box>

      <Box sx={{ flexGrow: 1, overflowY: 'auto', p: 2, bgcolor: '#fafafa' }}>
        {messages.length === 0 && (
          <Box sx={{ textAlign: 'center', py: 4 }}>
            <BotIcon sx={{ fontSize: 48, color: 'text.disabled', mb: 1 }} />
            <Typography variant="body2" color="text.secondary">
              Ask me about SSR items, estimates, or any infrastructure query.
            </Typography>
            <Box sx={{ mt: 2, display: 'flex', flexWrap: 'wrap', gap: 0.5, justifyContent: 'center' }}>
              {['Find SSR items for earthwork', 'Explain labour cess', 'What is earnest money?'].map(
                (suggestion) => (
                  <Chip
                    key={suggestion}
                    label={suggestion}
                    size="small"
                    variant="outlined"
                    onClick={() => setInput(suggestion)}
                    sx={{ cursor: 'pointer' }}
                  />
                )
              )}
            </Box>
          </Box>
        )}

        {messages.map((msg) => (
          <Box
            key={msg.id}
            sx={{
              display: 'flex',
              gap: 1,
              mb: 2,
              flexDirection: msg.type === 'user' ? 'row-reverse' : 'row',
            }}
          >
            <Avatar
              sx={{
                width: 28,
                height: 28,
                fontSize: '0.75rem',
                bgcolor: msg.type === 'user' ? 'primary.main' : msg.type === 'error' ? 'error.main' : 'secondary.main',
              }}
            >
              {msg.type === 'user' ? <UserIcon sx={{ fontSize: 16 }} /> : <BotIcon sx={{ fontSize: 16 }} />}
            </Avatar>
            <Paper
              variant="outlined"
              sx={{
                p: 1.5,
                maxWidth: '80%',
                bgcolor: msg.type === 'user' ? 'primary.50' : msg.type === 'error' ? 'error.50' : '#fff',
                borderColor: msg.type === 'error' ? 'error.200' : 'divider',
              }}
            >
              <Typography variant="body2" sx={{ whiteSpace: 'pre-wrap', fontSize: '0.813rem' }}>
                {msg.content}
              </Typography>
            </Paper>
          </Box>
        ))}

        {isLoading && (
          <Box sx={{ display: 'flex', gap: 1, mb: 2 }}>
            <Avatar sx={{ width: 28, height: 28, bgcolor: 'secondary.main' }}>
              <BotIcon sx={{ fontSize: 16 }} />
            </Avatar>
            <Paper variant="outlined" sx={{ p: 1.5 }}>
              <CircularProgress size={16} />
            </Paper>
          </Box>
        )}

        <div ref={messagesEndRef} />
      </Box>

      <Divider />

      <Box sx={{ p: 2, display: 'flex', gap: 1 }}>
        <TextField
          fullWidth
          size="small"
          placeholder="Ask a question..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
              e.preventDefault();
              handleSend();
            }
          }}
          disabled={isLoading}
          multiline
          maxRows={3}
        />
        <Button
          variant="contained"
          onClick={handleSend}
          disabled={!input.trim() || isLoading}
          sx={{ minWidth: 40, px: 1 }}
        >
          <SendIcon fontSize="small" />
        </Button>
      </Box>
    </Drawer>
  );
};

export default CoPilotWidget;

```

### File: `frontend/src/components/layout/Sidebar.tsx`

```tsx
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

```

### File: `frontend/src/components/layout/Topbar.tsx`

```tsx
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
import { useNavigate, useLocation } from 'react-router-dom';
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
            <Link underline="hover" color="inherit" href="/dashboard" sx={{ display: 'flex', alignItems: 'center' }}>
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
                <Link key={to} underline="hover" color="inherit" href={to} sx={{ textTransform: 'capitalize' }}>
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

```

### File: `frontend/src/components/layout/WorkspaceShell.tsx`

```tsx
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

```

### File: `frontend/src/components/ssr/ExcelWorkspace.tsx`

```tsx
import React, { useMemo, useRef } from 'react';
import { 
  Box, 
  Table, 
  TableBody, 
  TableCell, 
  TableContainer, 
  TableHead, 
  TableRow, 
  Paper, 
  Tabs, 
  Tab, 
  Typography,
  Stack,
  alpha,
  useTheme
} from '@mui/material';
import { 
  useReactTable, 
  getCoreRowModel, 
  flexRender,
  createColumnHelper
} from '@tanstack/react-table';
import { useVirtualizer } from '@tanstack/react-virtual';
import { SSRSheet, ExplorerRowData } from '../../types/ssr';

interface ExcelWorkspaceProps {
  sheets: SSRSheet[];
  selectedSheetIndex: number;
  onSheetChange: (index: number) => void;
  rows: ExplorerRowData[];
  density: 'compact' | 'standard';
  loading?: boolean;
}

const ROW_TYPE_STYLES: Record<string, { bg: string; fontWeight: number; color: string }> = {
  title: { bg: '#eff6ff', fontWeight: 800, color: '#1e40af' },
  header: { bg: '#f8fafc', fontWeight: 700, color: '#475569' },
  subheader: { bg: '#f1f5f9', fontWeight: 600, color: '#475569' },
  data: { bg: '#ffffff', fontWeight: 400, color: '#1e293b' },
  footer: { bg: '#f8fafc', fontWeight: 700, color: '#1e293b' },
  empty: { bg: '#ffffff', fontWeight: 400, color: '#94a3b8' },
  other: { bg: '#ffffff', fontWeight: 400, color: '#1e293b' },
};

const ExcelWorkspace: React.FC<ExcelWorkspaceProps> = ({
  sheets,
  selectedSheetIndex,
  onSheetChange,
  rows,
  density,
  loading = false,
}) => {
  const theme = useTheme();
  const parentRef = useRef<HTMLDivElement>(null);

  const selectedSheet = sheets[selectedSheetIndex];
  
  // Find max columns to define table structure
  const maxCols = useMemo(() => {
    let max = 0;
    rows.forEach(row => {
      row.cells.forEach(cell => {
        if (cell.col > max) max = cell.col;
      });
    });
    return max + 1;
  }, [rows]);

  const columns = useMemo(() => {
    const cols = [];
    // Row Index column (Sticky)
    cols.push({
      id: 'row_index',
      header: '#',
      accessorKey: 'row_index',
      size: 50,
    });

    for (let i = 0; i < maxCols; i++) {
      cols.push({
        id: `col_${i}`,
        header: String.fromCharCode(65 + (i % 26)) + (i >= 26 ? Math.floor(i / 26) : ''),
        accessorFn: (row: ExplorerRowData) => {
          const cell = row.cells.find(c => c.col === i);
          return cell ? cell.value : '';
        },
        size: 150,
      });
    }
    return cols;
  }, [maxCols]);

  const table = useReactTable({
    data: rows,
    columns,
    getCoreRowModel: getCoreRowModel(),
  });

  const { rows: tableRows } = table.getRowModel();

  const rowVirtualizer = useVirtualizer({
    count: tableRows.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => (density === 'compact' ? 32 : 44),
    overscan: 10,
  });

  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%', overflow: 'hidden' }}>
      {/* Sheet Tabs */}
      <Box sx={{ borderBottom: 1, borderColor: 'divider', backgroundColor: 'background.paper' }}>
        <Tabs
          value={selectedSheetIndex}
          onChange={(_, val) => onSheetChange(val)}
          variant="scrollable"
          scrollButtons="auto"
          sx={{ minHeight: 40 }}
        >
          {sheets.map((sheet, idx) => (
            <Tab 
              key={sheet.id} 
              label={
                <Stack direction="row" spacing={1} alignItems="center">
                  <Typography variant="caption" sx={{ fontWeight: 700 }}>{sheet.sheet_name}</Typography>
                  {sheet.data_rows && (
                    <Typography variant="caption" color="text.secondary" sx={{ fontSize: '10px' }}>
                      [{sheet.data_rows.length} rows]
                    </Typography>
                  )}
                </Stack>
              }
              sx={{ py: 1, minHeight: 40 }}
            />
          ))}
        </Tabs>
      </Box>

      {/* Virtualized Table Container */}
      <Box 
        ref={parentRef}
        sx={{ 
          flexGrow: 1, 
          overflow: 'auto', 
          backgroundColor: '#f1f5f9',
          position: 'relative'
        }}
      >
        <Table 
          stickyHeader 
          sx={{ 
            borderCollapse: 'separate', 
            borderSpacing: 0,
            tableLayout: 'fixed',
            width: 'fit-content',
            minWidth: '100%'
          }}
        >
          <TableHead>
            {table.getHeaderGroups().map(headerGroup => (
              <TableRow key={headerGroup.id}>
                {headerGroup.headers.map((header, idx) => (
                  <TableCell
                    key={header.id}
                    sx={{
                      width: header.column.getSize(),
                      backgroundColor: '#f8fafc',
                      color: '#64748b',
                      fontSize: '11px',
                      fontWeight: 800,
                      borderRight: '1px solid #e2e8f0',
                      borderBottom: '2px solid #cbd5e1',
                      textAlign: 'center',
                      position: idx === 0 ? 'sticky' : 'relative',
                      left: idx === 0 ? 0 : 'auto',
                      zIndex: idx === 0 ? 11 : 1,
                      p: 0.5
                    }}
                  >
                    {flexRender(header.column.columnDef.header, header.getContext())}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableHead>
          <TableBody sx={{ position: 'relative', height: `${rowVirtualizer.getTotalSize()}px` }}>
            {rowVirtualizer.getVirtualItems().map(virtualRow => {
              const row = tableRows[virtualRow.index];
              const rowData = row.original as ExplorerRowData;
              const style = ROW_TYPE_STYLES[rowData.row_type] || ROW_TYPE_STYLES.data;

              return (
                <TableRow
                  key={virtualRow.key}
                  data-index={virtualRow.index}
                  ref={rowVirtualizer.measureElement}
                  sx={{
                    position: 'absolute',
                    top: 0,
                    transform: `translateY(${virtualRow.start}px)`,
                    width: '100%',
                    display: 'flex',
                    backgroundColor: style.bg,
                    '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.05) }
                  }}
                >
                  {row.getVisibleCells().map((cell, idx) => (
                    <TableCell
                      key={cell.id}
                      sx={{
                        width: cell.column.getSize(),
                        fontSize: density === 'compact' ? '0.75rem' : '0.8125rem',
                        fontWeight: style.fontWeight,
                        color: style.color,
                        borderRight: '1px solid #e2e8f0',
                        borderBottom: '1px solid #e2e8f0',
                        whiteSpace: 'nowrap',
                        overflow: 'hidden',
                        textOverflow: 'ellipsis',
                        py: density === 'compact' ? 0.5 : 1,
                        px: 1.5,
                        position: idx === 0 ? 'sticky' : 'relative',
                        left: idx === 0 ? 0 : 'auto',
                        zIndex: idx === 0 ? 10 : 1,
                        backgroundColor: 'inherit'
                      }}
                    >
                      {flexRender(cell.column.columnDef.cell, cell.getContext())}
                    </TableCell>
                  ))}
                </TableRow>
              );
            })}
          </TableBody>
        </Table>

        {loading && rows.length === 0 && (
           <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%' }}>
             <Typography color="text.secondary">Loading sheet data...</Typography>
           </Box>
        )}

        {!loading && rows.length === 0 && (
          <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%' }}>
            <Typography color="text.secondary">No data available in this sheet.</Typography>
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default ExcelWorkspace;

```

### File: `frontend/src/components/ssr/ExplorerToolbar.tsx`

```tsx
import React from 'react';
import { 
  Stack, 
  FormControl, 
  InputLabel, 
  Select, 
  MenuItem, 
  TextField, 
  IconButton, 
  Tooltip, 
  Divider, 
  ToggleButtonGroup, 
  ToggleButton, 
  Typography,
  alpha,
  useTheme,
  Box,
  CircularProgress
} from '@mui/material';
import { 
  Refresh as RefreshIcon, 
  Search as SearchIcon, 
  FileDownload as ExportIcon,
  ViewQuilt as SplitViewIcon,
  Description as MarkdownViewIcon,
  Visibility as OriginalViewIcon,
  DensityMedium as MediumDensityIcon,
  DensitySmall as CompactDensityIcon,
} from '@mui/icons-material';

interface ExplorerToolbarProps {
  sourceFiles: any[];
  selectedFileId: number | null;
  onFileChange: (id: number) => void;
  onRefresh: () => void;
  viewMode: 'split' | 'original' | 'markdown';
  onViewModeChange: (mode: 'split' | 'original' | 'markdown') => void;
  density: 'compact' | 'standard';
  onDensityChange: (density: 'compact' | 'standard') => void;
  searchQuery: string;
  onSearchChange: (val: string) => void;
  onSearchSubmit: () => void;
  loading?: boolean;
}

const ExplorerToolbar: React.FC<ExplorerToolbarProps> = ({
  sourceFiles,
  selectedFileId,
  onFileChange,
  onRefresh,
  viewMode,
  onViewModeChange,
  density,
  onDensityChange,
  searchQuery,
  onSearchChange,
  onSearchSubmit,
  loading = false,
}) => {
  const theme = useTheme();

  return (
    <Stack direction="row" spacing={2} alignItems="center" flexWrap="wrap">
      <FormControl size="small" sx={{ minWidth: 240 }}>
        <InputLabel id="source-file-label">Source File</InputLabel>
        <Select
          labelId="source-file-label"
          value={selectedFileId || ''}
          label="Source File"
          onChange={(e) => onFileChange(Number(e.target.value))}
          disabled={loading}
          sx={{ backgroundColor: 'background.paper' }}
        >
          {sourceFiles.map((file) => (
            <MenuItem key={file.id} value={file.id}>
              <Stack direction="row" spacing={1} alignItems="center">
                <Box 
                  sx={{ 
                    width: 8, 
                    height: 8, 
                    borderRadius: '50%', 
                    bgcolor: file.file_type === 'excel' ? '#10b981' : '#3b82f6' 
                  }} 
                />
                <Typography variant="body2">{file.file_name}</Typography>
                <Typography variant="caption" color="text.secondary">
                  ({file.file_type.toUpperCase()})
                </Typography>
              </Stack>
            </MenuItem>
          ))}
        </Select>
      </FormControl>

      <TextField
        size="small"
        placeholder="Search items (Press Enter)..."
        value={searchQuery}
        onChange={(e) => onSearchChange(e.target.value)}
        onKeyDown={(e) => e.key === 'Enter' && onSearchSubmit()}
        disabled={!selectedFileId || loading}
        InputProps={{
          startAdornment: <SearchIcon fontSize="small" sx={{ mr: 1, color: 'text.secondary' }} />,
        }}
        sx={{ minWidth: 300, backgroundColor: 'background.paper' }}
      />

      <Box sx={{ flexGrow: 1 }} />

      <Stack direction="row" spacing={1} alignItems="center">
        <ToggleButtonGroup
          size="small"
          value={viewMode}
          exclusive
          onChange={(_, val) => val && onViewModeChange(val)}
          aria-label="view mode"
        >
          <ToggleButton value="split" aria-label="split view">
            <Tooltip title="Split View"><SplitViewIcon fontSize="small" /></Tooltip>
          </ToggleButton>
          <ToggleButton value="markdown" aria-label="markdown view">
            <Tooltip title="Markdown View"><MarkdownViewIcon fontSize="small" /></Tooltip>
          </ToggleButton>
          <ToggleButton value="original" aria-label="original view">
            <Tooltip title="Original Preview"><OriginalViewIcon fontSize="small" /></Tooltip>
          </ToggleButton>
        </ToggleButtonGroup>

        <Divider orientation="vertical" flexItem sx={{ mx: 0.5 }} />

        <ToggleButtonGroup
          size="small"
          value={density}
          exclusive
          onChange={(_, val) => val && onDensityChange(val)}
          aria-label="density"
        >
          <ToggleButton value="standard" aria-label="standard density">
            <Tooltip title="Standard Density"><MediumDensityIcon fontSize="small" /></Tooltip>
          </ToggleButton>
          <ToggleButton value="compact" aria-label="compact density">
            <Tooltip title="Compact Density"><CompactDensityIcon fontSize="small" /></Tooltip>
          </ToggleButton>
        </ToggleButtonGroup>

        <Divider orientation="vertical" flexItem sx={{ mx: 0.5 }} />

        <Tooltip title="Refresh Data">
          <IconButton onClick={onRefresh} disabled={loading || !selectedFileId} size="small">
            {loading ? <CircularProgress size={18} /> : <RefreshIcon fontSize="small" />}
          </IconButton>
        </Tooltip>

        <Tooltip title="Export Analysis">
          <IconButton disabled={loading || !selectedFileId} size="small">
            <ExportIcon fontSize="small" />
          </IconButton>
        </Tooltip>
      </Stack>
    </Stack>
  );
};

export default ExplorerToolbar;

```

### File: `frontend/src/components/ssr/IngestionMonitor.tsx`

```tsx
import React, { useEffect, useRef } from 'react';
import {
  Box,
  Typography,
  IconButton,
  Tooltip,
  Paper,
} from '@mui/material';
import {
  ContentCopy as CopyIcon,
  Terminal as TerminalIcon,
  FiberManualRecord as DotIcon,
} from '@mui/icons-material';
import type { LogEntry } from '../../types/ssr';

interface IngestionMonitorProps {
  logs: LogEntry[];
  status: string;
}

const IngestionMonitor: React.FC<IngestionMonitorProps> = ({ logs, status }) => {
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [logs]);

  const copyToClipboard = () => {
    const text = logs
      .map((l) => `[${l.timestamp}] ${l.level}: ${l.message}`)
      .join('\n');
    navigator.clipboard.writeText(text);
  };

  const getLevelColor = (level: string) => {
    switch (level) {
      case 'ERROR':
        return '#ff4444';
      case 'WARNING':
        return '#ffbb33';
      case 'SUCCESS':
        return '#00c851';
      default:
        return '#33b5e5';
    }
  };

  return (
    <Paper
      elevation={0}
      sx={{
        bgcolor: '#1e1e1e',
        color: '#d4d4d4',
        fontFamily: 'Consolas, Monaco, "Andale Mono", "Ubuntu Mono", monospace',
        fontSize: '0.85rem',
        borderRadius: 1,
        overflow: 'hidden',
        border: '1px solid #333',
        display: 'flex',
        flexDirection: 'column',
        height: 300,
      }}
    >
      <Box
        sx={{
          bgcolor: '#333',
          px: 1.5,
          py: 0.75,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
        }}
      >
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
          <TerminalIcon sx={{ fontSize: 16, color: '#999' }} />
          <Typography variant="caption" sx={{ color: '#999', fontWeight: 'bold', letterSpacing: 0.5 }}>
            SSR INGESTION MONITOR v1.0
          </Typography>
          {status === 'processing' && (
            <DotIcon
              sx={{
                fontSize: 12,
                color: '#00c851',
                animation: 'pulse 1.5s infinite',
                '@keyframes pulse': {
                  '0%': { opacity: 1 },
                  '50%': { opacity: 0.3 },
                  '100%': { opacity: 1 },
                },
              }}
            />
          )}
        </Box>
        <Tooltip title="Copy Logs">
          <IconButton size="small" onClick={copyToClipboard} sx={{ color: '#999' }}>
            <CopyIcon sx={{ fontSize: 16 }} />
          </IconButton>
        </Tooltip>
      </Box>

      <Box
        ref={scrollRef}
        sx={{
          flex: 1,
          overflowY: 'auto',
          p: 1.5,
          '&::-webkit-scrollbar': { width: 6 },
          '&::-webkit-scrollbar-thumb': { bgcolor: '#444', borderRadius: 3 },
        }}
      >
        {logs.length === 0 && (
          <Typography variant="caption" sx={{ color: '#666', fontStyle: 'italic' }}>
            Waiting for process initialization...
          </Typography>
        )}
        {logs.map((log, i) => (
          <Box key={i} sx={{ mb: 0.5, display: 'flex', gap: 1.5 }}>
            <Typography
              component="span"
              sx={{ color: '#569cd6', minWidth: 85, flexShrink: 0, fontSize: 'inherit' }}
            >
              [{log.timestamp}]
            </Typography>
            <Typography
              component="span"
              sx={{
                color: getLevelColor(log.level),
                fontWeight: 'bold',
                minWidth: 65,
                flexShrink: 0,
                fontSize: 'inherit',
              }}
            >
              {log.level}
            </Typography>
            <Typography component="span" sx={{ color: '#d4d4d4', fontSize: 'inherit' }}>
              {log.message}
            </Typography>
          </Box>
        ))}
        {status === 'processing' && (
          <Box sx={{ display: 'flex', gap: 1.5 }}>
            <Typography component="span" sx={{ color: '#666', fontSize: 'inherit' }}>
              _
            </Typography>
          </Box>
        )}
      </Box>
    </Paper>
  );
};

export default IngestionMonitor;

```

### File: `frontend/src/components/ssr/PDFMarkdownPanel.tsx`

```tsx
import React from 'react';
import { Box, Typography, Divider, alpha, useTheme } from '@mui/material';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFMarkdownPanelProps {
  page: SSRMarkdownPage | null;
  loading?: boolean;
}

const PDFMarkdownPanel: React.FC<PDFMarkdownPanelProps> = ({ page, loading = false }) => {
  const theme = useTheme();

  if (loading) {
    return (
      <Box sx={{ p: 4, textAlign: 'center' }}>
        <Typography color="text.secondary">Loading markdown content...</Typography>
      </Box>
    );
  }

  if (!page) {
    return (
      <Box sx={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <Typography color="text.secondary">Select a page to view markdown</Typography>
      </Box>
    );
  }

  return (
    <Box sx={{ p: { xs: 2, md: 4 }, height: '100%', overflow: 'auto', backgroundColor: 'background.paper' }}>
      <Box sx={{ maxWidth: 900, mx: 'auto' }}>
        <Box sx={{ mb: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <Typography variant="h5" sx={{ fontWeight: 800, color: 'text.primary' }}>
            Page {page.page_number} Reconstructed
          </Typography>
          <Typography variant="caption" color="text.secondary">
            Last updated: {new Date(page.updated_at).toLocaleString()}
          </Typography>
        </Box>
        
        <Divider sx={{ mb: 4 }} />

        <Box className="markdown-body">
          <ReactMarkdown remarkPlugins={[remarkGfm]}>
            {page.markdown_content || '_No markdown content available for this page._'}
          </ReactMarkdown>
        </Box>
        
        <Box sx={{ mt: 8, pt: 4, borderTop: '1px solid', borderColor: 'divider', textAlign: 'center' }}>
          <Typography variant="caption" color="text.secondary">
            --- End of Page {page.page_number} ---
          </Typography>
        </Box>
      </Box>
    </Box>
  );
};

export default PDFMarkdownPanel;

```

### File: `frontend/src/components/ssr/PDFOriginalPanel.tsx`

```tsx
import React from 'react';
import { Box, Typography, alpha } from '@mui/material';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFOriginalPanelProps {
  page: SSRMarkdownPage | null;
  loading?: boolean;
}

const PDFOriginalPanel: React.FC<PDFOriginalPanelProps> = ({ page, loading = false }) => {
  if (loading) {
    return (
      <Box sx={{ p: 4, textAlign: 'center' }}>
        <Typography color="text.secondary">Loading original preview...</Typography>
      </Box>
    );
  }

  if (!page) {
    return (
      <Box sx={{ height: '100%', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <Typography color="text.secondary">Select a page to view original</Typography>
      </Box>
    );
  }

  return (
    <Box 
      sx={{ 
        height: '100%', 
        backgroundColor: '#525659', // Standard PDF viewer background
        display: 'flex', 
        flexDirection: 'column',
        overflow: 'auto',
        p: 2
      }}
    >
      <Box 
        sx={{ 
          maxWidth: '100%', 
          width: 'fit-content', 
          mx: 'auto', 
          backgroundColor: 'white',
          boxShadow: '0 4px 12px rgba(0,0,0,0.3)',
          minHeight: '800px',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          p: 1
        }}
      >
        {page.page_image ? (
          <img 
            src={page.page_image} 
            alt={`Page ${page.page_number} original`}
            style={{ maxWidth: '100%', height: 'auto', display: 'block' }}
          />
        ) : (
          <Box sx={{ p: 4, textAlign: 'center' }}>
            <Typography variant="h6" color="text.secondary" gutterBottom>
              Page {page.page_number} Original
            </Typography>
            <Typography variant="body2" color="text.disabled">
              Original page preview not available for this document.
            </Typography>
            <Box 
              sx={{ 
                mt: 4, 
                width: 200, 
                height: 300, 
                border: '2px dashed', 
                borderColor: 'divider', 
                mx: 'auto',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center'
              }}
            >
              <Typography variant="caption" color="text.disabled">PDF SNAPSHOT</Typography>
            </Box>
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default PDFOriginalPanel;

```

### File: `frontend/src/components/ssr/PDFPageNavigator.tsx`

```tsx
import React, { useRef } from 'react';
import { 
  Box, 
  List, 
  ListItemButton, 
  ListItemText, 
  Typography, 
  Chip, 
  Tooltip,
  alpha, 
  useTheme 
} from '@mui/material';
import { useVirtualizer } from '@tanstack/react-virtual';
import { TableChartOutlined as TableIcon } from '@mui/icons-material';

interface PDFPageNavigatorProps {
  pages: any[];
  selectedPageId: number | null;
  onPageSelect: (id: number) => void;
  loading?: boolean;
}

const PDFPageNavigator: React.FC<PDFPageNavigatorProps> = ({
  pages,
  selectedPageId,
  onPageSelect,
  loading = false,
}) => {
  const theme = useTheme();
  const parentRef = useRef<HTMLDivElement>(null);

  const rowVirtualizer = useVirtualizer({
    count: pages.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 48,
    overscan: 5,
  });

  return (
    <Box 
      ref={parentRef}
      sx={{ 
        height: '100%', 
        overflow: 'auto', 
        borderRight: '1px solid', 
        borderColor: 'divider',
        backgroundColor: 'background.paper'
      }}
    >
      <Box
        sx={{
          height: `${rowVirtualizer.getTotalSize()}px`,
          width: '100%',
          position: 'relative',
        }}
      >
        {rowVirtualizer.getVirtualItems().map((virtualRow) => {
          const page = pages[virtualRow.index];
          const isSelected = selectedPageId === page.id;

          return (
            <Box
              key={virtualRow.key}
              sx={{
                position: 'absolute',
                top: 0,
                left: 0,
                width: '100%',
                height: `${virtualRow.size}px`,
                transform: `translateY(${virtualRow.start}px)`,
              }}
            >
              <ListItemButton
                selected={isSelected}
                onClick={() => onPageSelect(page.id)}
                sx={{
                  height: '100%',
                  px: 2,
                  py: 1,
                  borderBottom: '1px solid',
                  borderColor: alpha(theme.palette.divider, 0.5),
                  '&.Mui-selected': {
                    backgroundColor: alpha(theme.palette.primary.main, 0.1),
                    borderLeft: `4px solid ${theme.palette.primary.main}`,
                    '&:hover': { backgroundColor: alpha(theme.palette.primary.main, 0.15) },
                  },
                }}
              >
                <ListItemText
                  primary={
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <Typography variant="body2" sx={{ fontWeight: isSelected ? 800 : 500 }}>
                        Page {page.page_number}
                      </Typography>
                      {page.has_table && (
                        <Tooltip title="Contains Tables">
                          <TableIcon sx={{ fontSize: 14, color: 'primary.main' }} />
                        </Tooltip>
                      )}
                    </Box>
                  }
                  secondary={
                    page.ocr_confidence && (
                      <Typography variant="caption" color="text.secondary">
                        OCR: {(page.ocr_confidence * 100).toFixed(0)}%
                      </Typography>
                    )
                  }
                />
              </ListItemButton>
            </Box>
          );
        })}
      </Box>
      {pages.length === 0 && !loading && (
        <Box sx={{ p: 3, textAlign: 'center' }}>
          <Typography variant="body2" color="text.secondary">No pages found.</Typography>
        </Box>
      )}
    </Box>
  );
};

export default PDFPageNavigator;

```

### File: `frontend/src/components/ssr/PDFWorkspace.tsx`

```tsx
import React, { useState } from 'react';
import { Box, IconButton, Tooltip, Divider, alpha, useTheme } from '@mui/material';
import { 
  ChevronLeft as ChevronLeftIcon, 
  ChevronRight as ChevronRightIcon 
} from '@mui/icons-material';
import PDFPageNavigator from './PDFPageNavigator';
import PDFMarkdownPanel from './PDFMarkdownPanel';
import PDFOriginalPanel from './PDFOriginalPanel';
import { SSRMarkdownPage } from '../../types/ssr';

interface PDFWorkspaceProps {
  pages: any[];
  selectedPageId: number | null;
  selectedPageData: SSRMarkdownPage | null;
  onPageSelect: (id: number) => void;
  viewMode: 'split' | 'original' | 'markdown';
  initialPage?: number;
  initialView?: 'split' | 'original' | 'markdown';
  loading?: boolean;
  pageLoading?: boolean;
}

const PDFWorkspace: React.FC<PDFWorkspaceProps> = ({
  pages,
  selectedPageId,
  selectedPageData,
  onPageSelect,
  viewMode,
  loading = false,
  pageLoading = false,
}) => {
  const theme = useTheme();
  const [navCollapsed, setNavCollapsed] = useState(false);

  return (
    <Box sx={{ display: 'flex', height: '100%', overflow: 'hidden' }}>
      {/* Page Navigator */}
      <Box 
        sx={{ 
          width: navCollapsed ? 0 : 240, 
          height: '100%',
          transition: theme.transitions.create('width'),
          overflow: 'hidden',
          position: 'relative'
        }}
      >
        <PDFPageNavigator 
          pages={pages} 
          selectedPageId={selectedPageId} 
          onPageSelect={onPageSelect} 
          loading={loading}
        />
        <IconButton
          size="small"
          onClick={() => setNavCollapsed(!navCollapsed)}
          sx={{
            position: 'absolute',
            right: -12,
            top: '50%',
            transform: 'translateY(-50%)',
            zIndex: 10,
            backgroundColor: 'background.paper',
            border: '1px solid',
            borderColor: 'divider',
            '&:hover': { backgroundColor: '#f1f5f9' }
          }}
        >
          {navCollapsed ? <ChevronRightIcon fontSize="small" /> : <ChevronLeftIcon fontSize="small" />}
        </IconButton>
      </Box>

      {/* Main Panel(s) */}
      <Box sx={{ flexGrow: 1, display: 'flex', height: '100%', overflow: 'hidden' }}>
        {(viewMode === 'split' || viewMode === 'original') && (
          <Box sx={{ flexGrow: viewMode === 'split' ? 1 : 2, height: '100%', borderRight: viewMode === 'split' ? '1px solid' : 'none', borderColor: 'divider' }}>
            <PDFOriginalPanel page={selectedPageData} loading={pageLoading} />
          </Box>
        )}
        
        {(viewMode === 'split' || viewMode === 'markdown') && (
          <Box sx={{ flexGrow: viewMode === 'split' ? 1 : 2, height: '100%' }}>
            <PDFMarkdownPanel page={selectedPageData} loading={pageLoading} />
          </Box>
        )}
      </Box>
    </Box>
  );
};

export default PDFWorkspace;

```

### File: `frontend/src/index.css`

```css
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --topbar-height: 56px;
  --sidebar-width: 260px;
  --sidebar-collapsed-width: 72px;
}

body {
  margin: 0;
  padding: 0;
  font-family: 'Inter', system-ui, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  background-color: #f8fafc;
  color: #0f172a;
  overflow: hidden; /* Prevent body-level scrolling for workspace-first design */
}

#root {
  height: 100vh;
  width: 100vw;
}

/* Scrollbar Styles */
* {
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 transparent;
}

*::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}

*::-webkit-scrollbar-track {
  background: transparent;
}

*::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 10px;
}

*::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

/* Animation Utilities */
.fade-enter {
  opacity: 0;
}
.fade-enter-active {
  opacity: 1;
  transition: opacity 200ms ease-in;
}
.fade-exit {
  opacity: 1;
}
.fade-exit-active {
  opacity: 0;
  transition: opacity 200ms ease-in;
}

/* Markdown Styling */
.markdown-body {
  font-family: 'Inter', sans-serif;
  font-size: 0.9375rem;
  line-height: 1.6;
  color: #334155;
}

.markdown-body h1, .markdown-body h2, .markdown-body h3 {
  font-family: 'Outfit', sans-serif;
  color: #0f172a;
  margin-top: 1.5em;
  margin-bottom: 0.5em;
}

.markdown-body table {
  width: 100%;
  border-collapse: collapse;
  margin: 1.5em 0;
  font-size: 0.8125rem;
}

.markdown-body table th, .markdown-body table td {
  border: 1px solid #e2e8f0;
  padding: 8px 12px;
  text-align: left;
}

.markdown-body table th {
  background-color: #f8fafc;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #475569;
}

.markdown-body table tr:nth-child(even) {
  background-color: #f8fafc;
}

.markdown-body blockquote {
  border-left: 4px solid #e2e8f0;
  padding-left: 1em;
  margin-left: 0;
  color: #64748b;
  font-style: italic;
}

.markdown-body pre {
  background-color: #f1f5f9;
  padding: 1em;
  border-radius: 8px;
  overflow-x: auto;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.8125rem;
}

.markdown-body code {
  font-family: 'JetBrains Mono', monospace;
  background-color: #f1f5f9;
  padding: 0.2em 0.4em;
  border-radius: 4px;
  font-size: 0.875em;
}

```

### File: `frontend/src/layouts/AuthLayout.tsx`

```tsx
import React from 'react';
import { Box, Container } from '@mui/material';
import { Outlet } from 'react-router-dom';

const AuthLayout: React.FC = () => (
  <Box
    sx={{
      minHeight: '100vh',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      bgcolor: 'background.default',
    }}
  >
    <Container maxWidth="sm">
      <Outlet />
    </Container>
  </Box>
);

export default AuthLayout;

```

### File: `frontend/src/layouts/MainLayout.tsx`

```tsx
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

```

### File: `frontend/src/legacy/Billing/MeasurementBookCreator.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import {
  Box, Paper, Typography, Grid, TextField, Button, Table, TableBody,
  TableCell, TableContainer, TableHead, TableRow, Alert, MenuItem,
  Select, FormControl, InputLabel, CircularProgress
} from '@mui/material';
import { Save as SaveIcon } from '@mui/icons-material';
import { billingApi } from '../../services/billingApi';

interface WorkOrderOption {
  id: number;
  work_order_number: string;
  contractor_name: string;
  work_order_amount: number;
  status: string;
}

interface MeasurementItem {
  work_order_item_id: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  previous_quantity: number;
  current_quantity: number;
  cumulative_quantity: number;
  amount: number;
  location: string;
}

const MeasurementBookCreator: React.FC = () => {
  const [workOrders, setWorkOrders] = useState<WorkOrderOption[]>([]);
  const [selectedWorkOrderId, setSelectedWorkOrderId] = useState<number | ''>('');
  const [items, setItems] = useState<MeasurementItem[]>([]);
  const [periodFrom, setPeriodFrom] = useState('');
  const [periodTo, setPeriodTo] = useState('');
  const [loading, setLoading] = useState(false);
  const [loadingWorkOrders, setLoadingWorkOrders] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadWorkOrders = async () => {
      try {
        setLoadingWorkOrders(true);
        const res = await billingApi.listWorkOrders();
        setWorkOrders(res.data || res.results || []);
      } catch (e) {
        setError('Failed to load work orders');
      } finally {
        setLoadingWorkOrders(false);
      }
    };
    loadWorkOrders();
  }, []);

  const handleWorkOrderSelect = async (workOrderId: number) => {
    setSelectedWorkOrderId(workOrderId);
    setItems([]);
    setError(null);

    try {
      const res = await billingApi.getWorkOrderDetails(workOrderId);
      setItems(
        (res.data.items || []).map((it: any) => ({
          work_order_item_id: it.id,
          item_number: it.item_number,
          description: it.description,
          unit: it.unit,
          rate: parseFloat(it.estimated_rate || it.rate || 0),
          previous_quantity: parseFloat(it.previous_quantity || 0),
          current_quantity: 0,
          cumulative_quantity: parseFloat(it.previous_quantity || 0),
          amount: 0,
          location: '',
        }))
      );
    } catch (e) {
      setError('Failed to load work order details');
    }
  };

  const updateQty = (idx: number, qty: number) => {
    const newItems = [...items];
    newItems[idx] = {
      ...newItems[idx],
      current_quantity: qty,
      amount: qty * newItems[idx].rate,
      cumulative_quantity: newItems[idx].previous_quantity + qty,
    };
    setItems(newItems);
  };

  const handleSave = async () => {
    if (!selectedWorkOrderId) {
      setError('Please select a work order first');
      return;
    }
    try {
      setLoading(true);
      setError(null);
      await billingApi.createMeasurementBook({
        work_order_id: selectedWorkOrderId,
        period_from: periodFrom,
        period_to: periodTo,
        items,
      });
      alert('MB Created successfully!');
    } catch (e: any) {
      const msg =
        e.response?.data?.error ||
        e.response?.data?.detail ||
        'Failed to create MB';
      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" gutterBottom>
        Measurement Book Entry
      </Typography>
      {error && <Alert severity="error">{error}</Alert>}

      <Paper sx={{ p: 2, mb: 2 }}>
        <Grid container spacing={2}>
          <Grid item xs={12}>
            <FormControl fullWidth>
              <InputLabel>Work Order</InputLabel>
              {loadingWorkOrders ? (
                <CircularProgress size={24} />
              ) : (
                <Select
                  value={selectedWorkOrderId}
                  onChange={(e) =>
                    handleWorkOrderSelect(e.target.value as number)
                  }
                  label="Work Order"
                >
                  <MenuItem value="">
                    <em>Select a Work Order</em>
                  </MenuItem>
                  {workOrders.map((wo) => (
                    <MenuItem key={wo.id} value={wo.id}>
                      {wo.work_order_number} — {wo.contractor_name} (
                      {wo.status})
                    </MenuItem>
                  ))}
                </Select>
              )}
            </FormControl>
          </Grid>
          <Grid item xs={6}>
            <TextField
              label="Period From"
              type="date"
              fullWidth
              InputLabelProps={{ shrink: true }}
              value={periodFrom}
              onChange={(e) => setPeriodFrom(e.target.value)}
            />
          </Grid>
          <Grid item xs={6}>
            <TextField
              label="Period To"
              type="date"
              fullWidth
              InputLabelProps={{ shrink: true }}
              value={periodTo}
              onChange={(e) => setPeriodTo(e.target.value)}
            />
          </Grid>
        </Grid>
      </Paper>

      {items.length > 0 && (
        <>
          <TableContainer component={Paper}>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>Item</TableCell>
                  <TableCell>Unit</TableCell>
                  <TableCell>Rate</TableCell>
                  <TableCell>Prev Qty</TableCell>
                  <TableCell>Current Qty</TableCell>
                  <TableCell>Cumulative</TableCell>
                  <TableCell>Amount</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {items.map((it, idx) => (
                  <TableRow key={it.work_order_item_id}>
                    <TableCell>
                      {it.item_number}: {it.description}
                    </TableCell>
                    <TableCell>{it.unit}</TableCell>
                    <TableCell>{it.rate.toFixed(2)}</TableCell>
                    <TableCell>{it.previous_quantity.toFixed(3)}</TableCell>
                    <TableCell>
                      <TextField
                        type="number"
                        size="small"
                        inputProps={{ min: 0, step: 0.001 }}
                        value={it.current_quantity || ''}
                        onChange={(e) =>
                          updateQty(idx, parseFloat(e.target.value) || 0)
                        }
                      />
                    </TableCell>
                    <TableCell>{it.cumulative_quantity.toFixed(3)}</TableCell>
                    <TableCell>{it.amount.toFixed(2)}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
          <Box sx={{ mt: 2, display: 'flex', justifyContent: 'flex-end' }}>
            <Button
              variant="contained"
              startIcon={<SaveIcon />}
              onClick={handleSave}
              disabled={loading || !periodFrom || !periodTo}
            >
              {loading ? 'Saving...' : 'Save MB'}
            </Button>
          </Box>
        </>
      )}
    </Box>
  );
};

export default MeasurementBookCreator;

```

### File: `frontend/src/legacy/CoPilot/CoPilotWidget.tsx`

```tsx
import React, { useState, useEffect, useRef } from 'react';
import {
  Box, Paper, Typography, TextField, Button, IconButton, Avatar, Chip,
  Divider, CircularProgress, Dialog, DialogTitle, DialogContent, MenuItem,
  FormControl, InputLabel, Select
} from '@mui/material';
import {
  Send as SendIcon, Close as CloseIcon, SmartToy as BotIcon,
  Person as UserIcon
} from '@mui/icons-material';
import { aiApi } from '../../services/aiApi';

const CoPilotWidget: React.FC = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [conversations, setConversations] = useState<any[]>([]);
  const [currentConversation, setCurrentConversation] = useState<number | null>(null);
  const [messages, setMessages] = useState<any[]>([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [type, setType] = useState('general');
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => { if (isOpen) loadConversations(); }, [isOpen]);
  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);

  const loadConversations = async () => {
    try {
      const res = await aiApi.getConversations();
      setConversations(res.data.results || res.data);
    } catch (e) { console.error(e); }
  };

  const startNew = async () => {
    try {
      const res = await aiApi.createConversation({ type, title: `Chat ${new Date().toLocaleTimeString()}` });
      setCurrentConversation(res.data.data.id);
      setMessages([]);
    } catch (e) { console.error(e); }
  };

  const loadConversation = async (id: number) => {
    try {
      const res = await aiApi.getMessages(id);
      setCurrentConversation(id);
      setMessages(res.data.results || res.data);
    } catch (e) { console.error(e); }
  };

  const send = async () => {
    if (!inputMessage.trim() || !currentConversation) return;
    const msg = inputMessage;
    setInputMessage('');
    setMessages(prev => [...prev, { message_type: 'user', content: msg }]);
    setIsLoading(true);
    try {
      const res = await aiApi.sendMessage(currentConversation, msg);
      setMessages(prev => [...prev, res.data.data]);
    } catch (e) { console.error(e); } finally { setIsLoading(false); }
  };

  return (
    <>
      <IconButton onClick={() => setIsOpen(true)} sx={{ position: 'fixed', bottom: 20, right: 20, bgcolor: 'primary.main', color: 'white', '&:hover': { bgcolor: 'primary.dark' } }}>
        <BotIcon />
      </IconButton>
      <Dialog open={isOpen} onClose={() => setIsOpen(false)} fullWidth maxWidth="sm">
        <DialogTitle sx={{ display: 'flex', justifyContent: 'space-between' }}>
          AI CoPilot
          <IconButton onClick={() => setIsOpen(false)}><CloseIcon /></IconButton>
        </DialogTitle>
        <DialogContent sx={{ height: '500px', display: 'flex', flexDirection: 'column' }}>
          {!currentConversation ? (
            <Box sx={{ p: 2, textAlign: 'center' }}>
              <Typography gutterBottom>Start a conversation to get AI assistance</Typography>
              <FormControl fullWidth sx={{ mb: 2 }}>
                <InputLabel>Type</InputLabel>
                <Select value={type} onChange={e => setType(e.target.value)} label="Type">
                  <MenuItem value="general">General</MenuItem>
                  <MenuItem value="ssr_query">SSR Query</MenuItem>
                  <MenuItem value="estimation">Estimation</MenuItem>
                </Select>
              </FormControl>
              <Button variant="contained" onClick={startNew}>Start Chat</Button>
              <Divider sx={{ my: 2 }} />
              {conversations.map(c => (
                <Paper key={c.id} sx={{ p: 1, mb: 1, cursor: 'pointer' }} onClick={() => loadConversation(c.id)}>
                  <Typography variant="body2">{c.title}</Typography>
                </Paper>
              ))}
            </Box>
          ) : (
            <>
              <Box sx={{ flex: 1, overflowY: 'auto', p: 1 }}>
                {messages.map((m, i) => (
                  <Box key={i} sx={{ display: 'flex', mb: 1, justifyContent: m.message_type === 'user' ? 'flex-end' : 'flex-start' }}>
                    <Paper sx={{ p: 1, bgcolor: m.message_type === 'user' ? 'primary.light' : 'grey.200' }}>
                      <Typography variant="body2">{m.content}</Typography>
                    </Paper>
                  </Box>
                ))}
                {isLoading && <CircularProgress size={20} />}
                <div ref={endRef} />
              </Box>
              <Box sx={{ display: 'flex', mt: 1 }}>
                <TextField fullWidth size="small" value={inputMessage} onChange={e => setInputMessage(e.target.value)} onKeyPress={e => e.key === 'Enter' && send()} />
                <IconButton onClick={send} color="primary"><SendIcon /></IconButton>
              </Box>
            </>
          )}
        </DialogContent>
      </Dialog>
    </>
  );
};

export default CoPilotWidget;

```

### File: `frontend/src/legacy/Dashboard.tsx`

```tsx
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

```

### File: `frontend/src/legacy/EstimateWizard/EstimateWizard.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import {
  Box,
  Stepper,
  Step,
  StepLabel,
  Paper,
  Typography,
  Button,
  Alert,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions
} from '@mui/material';
import { estimateApi } from '../../services/estimateApi';
import { ProjectEstimate, SSRVersion } from '../../types/estimator';
import Step1BasicInfo from './Step1BasicInfo';
import Step2SSRSelection from './Step2SSRSelection';
import Step3BOQBuilder from './Step3BOQBuilder';
import Step4Review from './Step4Review';

const steps = ['Basic Information', 'SSR Selection', 'BOQ Builder', 'Review & Submit'];

const EstimateWizard: React.FC = () => {
  const [activeStep, setActiveStep] = useState(0);
  const [estimate, setEstimate] = useState<Partial<ProjectEstimate>>({});
  const [ssrVersions, setSsrVersions] = useState<SSRVersion[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    loadSSRVersions();
  }, []);

  const loadSSRVersions = async () => {
    try {
      const response = await estimateApi.getSSRVersions();
      setSsrVersions(response.data || []);
    } catch (err: any) {
      setError('Failed to load SSR versions');
    }
  };

  const handleNext = () => {
    setActiveStep((prevStep) => prevStep + 1);
  };

  const handleBack = () => {
    setActiveStep((prevStep) => prevStep - 1);
  };

  const handleBasicInfoSubmit = (data: any) => {
    setEstimate({ ...estimate, ...data });
    handleNext();
  };

  const handleSSRSelection = (ssrVersion: SSRVersion) => {
    setEstimate({ ...estimate, ssr_version: ssrVersion.id });
    handleNext();
  };

  const handleBOQComplete = (boqItems: any[]) => {
    setEstimate({ ...estimate, boq_items: boqItems });
    handleNext();
  };

  const handleSubmitEstimate = async () => {
    try {
      setLoading(true);
      const response = await estimateApi.createEstimate(estimate);
      setSuccess('Estimate created successfully!');
      setEstimate(response.data);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Failed to create estimate');
    } finally {
      setLoading(false);
    }
  };

  const renderStep = () => {
    switch (activeStep) {
      case 0:
        return (
          <Step1BasicInfo
            data={estimate}
            onSubmit={handleBasicInfoSubmit}
            onCancel={() => window.history.back()}
          />
        );
      case 1:
        return (
          <Step2SSRSelection
            versions={ssrVersions}
            onSelect={handleSSRSelection}
            onBack={handleBack}
          />
        );
      case 2:
        return (
          <Step3BOQBuilder
            ssrVersionId={estimate.ssr_version || 0}
            onComplete={handleBOQComplete}
            onBack={handleBack}
          />
        );
      case 3:
        return (
          <Step4Review
            estimate={estimate}
            onSubmit={handleSubmitEstimate}
            onBack={handleBack}
            loading={loading}
          />
        );
      default:
        return <Typography>Unknown step</Typography>;
    }
  };

  return (
    <Box sx={{ p: 3 }}>
      <Paper sx={{ p: 3, mb: 3 }}>
        <Typography variant="h4" gutterBottom>
          Create New Estimate
        </Typography>
        <Stepper activeStep={activeStep} sx={{ mb: 3 }}>
          {steps.map((label) => (
            <Step key={label}>
              <StepLabel>{label}</StepLabel>
            </Step>
          ))}
        </Stepper>

        {error && (
          <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
            {error}
          </Alert>
        )}

        {success && (
          <Alert severity="success" sx={{ mb: 2 }} onClose={() => setSuccess(null)}>
            {success}
          </Alert>
        )}

        {renderStep()}
      </Paper>

      <Dialog open={!!success} onClose={() => setSuccess(null)}>
        <DialogTitle>Estimate Created</DialogTitle>
        <DialogContent>
          <Typography>
            Your estimate has been created successfully. Estimate number: {estimate.estimate_number}
          </Typography>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => window.location.reload()}>Create Another</Button>
          <Button onClick={() => window.location.href = '/estimates'}>View Estimates</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default EstimateWizard;

```

### File: `frontend/src/legacy/EstimateWizard/Step1BasicInfo.tsx`

```tsx
import React from 'react';
import { Box, TextField, Button, Grid, MenuItem } from '@mui/material';

interface Step1BasicInfoProps {
  data: any;
  onSubmit: (data: any) => void;
  onCancel: () => void;
}

const Step1BasicInfo: React.FC<Step1BasicInfoProps> = ({ data, onSubmit, onCancel }) => {
  const [formData, setFormData] = React.useState({
    title: data.title || '',
    location: data.location || '',
    department: data.department || '',
    estimate_type: data.estimate_type || 'Original',
    funding_source: data.funding_source || '',
    scheme: data.scheme || '',
    remarks: data.remarks || ''
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  return (
    <Box component="form" onSubmit={(e) => { e.preventDefault(); onSubmit(formData); }}>
      <Grid container spacing={3}>
        <Grid item xs={12}>
          <TextField name="title" label="Estimate Title" fullWidth value={formData.title} onChange={handleChange} required />
        </Grid>
        <Grid item xs={6}>
          <TextField name="location" label="Location" fullWidth value={formData.location} onChange={handleChange} required />
        </Grid>
        <Grid item xs={6}>
          <TextField name="department" label="Department" fullWidth value={formData.department} onChange={handleChange} required />
        </Grid>
        <Grid item xs={6}>
          <TextField name="estimate_type" label="Estimate Type" select fullWidth value={formData.estimate_type} onChange={handleChange}>
            <MenuItem value="Original">Original</MenuItem>
            <MenuItem value="Revised">Revised</MenuItem>
            <MenuItem value="Supplementary">Supplementary</MenuItem>
          </TextField>
        </Grid>
        <Grid item xs={6}>
          <TextField name="funding_source" label="Funding Source" fullWidth value={formData.funding_source} onChange={handleChange} />
        </Grid>
        <Grid item xs={12}>
          <TextField name="remarks" label="Remarks" multiline rows={3} fullWidth value={formData.remarks} onChange={handleChange} />
        </Grid>
      </Grid>
      <Box sx={{ mt: 3, display: 'flex', justifyContent: 'space-between' }}>
        <Button onClick={onCancel}>Cancel</Button>
        <Button type="submit" variant="contained">Next</Button>
      </Box>
    </Box>
  );
};

export default Step1BasicInfo;

```

### File: `frontend/src/legacy/EstimateWizard/Step2SSRSelection.tsx`

```tsx
import React from "react";
import {
  Box, Button, Typography, List, ListItemButton, ListItemText, Paper,
} from "@mui/material";
import { SSRVersion } from "../../types/estimator";

interface Step2SSRSelectionProps {
  versions: SSRVersion[];
  onSelect: (version: SSRVersion) => void;
  onBack: () => void;
}

const Step2SSRSelection: React.FC<Step2SSRSelectionProps> = ({
  versions,
  onSelect,
  onBack,
}) => (
  <Box>
    <Typography variant="h6" gutterBottom>
      Select SSR Version
    </Typography>
    <Paper sx={{ maxHeight: 400, overflow: "auto", mb: 3 }}>
      <List>
        {versions.map((version) => (
          <ListItemButton
            key={version.id}
            onClick={() => onSelect(version)}
          >
            <ListItemText
              primary={version.name}
              secondary={`Version ${version.version_number}`}
            />
          </ListItemButton>
        ))}
        {versions.length === 0 && (
          <ListItemButton disabled>
            <ListItemText primary="No SSR versions available" />
          </ListItemButton>
        )}
      </List>
    </Paper>
    <Box sx={{ display: "flex", justifyContent: "space-between" }}>
      <Button onClick={onBack}>Back</Button>
    </Box>
  </Box>
);

export default Step2SSRSelection;

```

### File: `frontend/src/legacy/EstimateWizard/Step3BOQBuilder.tsx`

```tsx
import React, { useState } from "react";
import {
  Box, Paper, Typography, Button, Table, TableBody,
  TableCell, TableContainer, TableHead, TableRow,
  TextField, IconButton, Dialog, DialogTitle,
  DialogContent, DialogActions, List, ListItemButton,
  ListItemText, Alert,
} from "@mui/material";
import {
  Add as AddIcon, Search as SearchIcon, Delete as DeleteIcon,
} from "@mui/icons-material";
import { estimateApi } from "../../services/estimateApi";
import { BOQItem } from "../../types/estimator";

interface Step3BOQBuilderProps {
  ssrVersionId: number;
  onComplete: (items: BOQItem[]) => void;
  onBack: () => void;
}

const Step3BOQBuilder: React.FC<Step3BOQBuilderProps> = ({
  ssrVersionId,
  onComplete,
  onBack,
}) => {
  const [boqItems, setBoqItems] = useState<BOQItem[]>([]);
  const [searchDialogOpen, setSearchDialogOpen] = useState(false);
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [searchQuery, setSearchQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSearchSSR = async () => {
    try {
      setLoading(true);
      const response = await estimateApi.searchSSRItems(searchQuery, {
        ssr_version: ssrVersionId,
      });
      setSearchResults(response.data || []);
    } catch {
      setError("Search failed");
    } finally {
      setLoading(false);
    }
  };

  const addSSRItem = (ssrItem: any) => {
    const newItem: BOQItem = {
      item_number: `${boqItems.length + 1}`,
      description: ssrItem.description,
      unit: ssrItem.unit,
      rate: ssrItem.rate,
      quantity: 1,
      total_amount: ssrItem.rate,
      is_ssr_based: true,
      ssr_item: ssrItem.id,
    };
    setBoqItems([...boqItems, newItem]);
    setSearchDialogOpen(false);
    setSearchQuery("");
  };

  const addManualItem = () => {
    setBoqItems([
      ...boqItems,
      {
        item_number: `${boqItems.length + 1}`,
        description: "",
        unit: "",
        rate: 0,
        quantity: 1,
        total_amount: 0,
        is_ssr_based: false,
      },
    ]);
  };

  const updateItem = (index: number, field: string, value: any) => {
    const updated = [...boqItems];
    updated[index] = { ...updated[index], [field]: value };
    if (field === "rate" || field === "quantity") {
      updated[index].total_amount =
        (updated[index].rate || 0) * (updated[index].quantity || 0);
    }
    setBoqItems(updated);
  };

  const deleteItem = (index: number) => {
    setBoqItems(boqItems.filter((_, i) => i !== index));
  };

  const totalAmount = boqItems.reduce(
    (acc, item) => acc + (item.total_amount || 0),
    0
  );

  return (
    <Box>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
          {error}
        </Alert>
      )}

      <Box sx={{ mb: 2, display: "flex", justifyContent: "space-between" }}>
        <Typography variant="h6">BOQ Items</Typography>
        <Box>
          <Button
            startIcon={<AddIcon />}
            onClick={() => setSearchDialogOpen(true)}
            sx={{ mr: 1 }}
          >
            Add from SSR
          </Button>
          <Button startIcon={<AddIcon />} onClick={addManualItem}>
            Add Manual Item
          </Button>
        </Box>
      </Box>

      <TableContainer component={Paper} sx={{ mb: 3 }}>
        <Table size="small">
          <TableHead>
            <TableRow>
              <TableCell>#</TableCell>
              <TableCell>Description</TableCell>
              <TableCell>Unit</TableCell>
              <TableCell>Rate</TableCell>
              <TableCell>Qty</TableCell>
              <TableCell>Total</TableCell>
              <TableCell />
            </TableRow>
          </TableHead>
          <TableBody>
            {boqItems.map((item, index) => (
              <TableRow key={index}>
                <TableCell>{item.item_number}</TableCell>
                <TableCell>
                  <TextField
                    fullWidth
                    size="small"
                    value={item.description}
                    onChange={(e) =>
                      updateItem(index, "description", e.target.value)
                    }
                  />
                </TableCell>
                <TableCell>
                  <TextField
                    size="small"
                    value={item.unit}
                    onChange={(e) => updateItem(index, "unit", e.target.value)}
                  />
                </TableCell>
                <TableCell>
                  <TextField
                    type="number"
                    size="small"
                    value={item.rate}
                    onChange={(e) =>
                      updateItem(index, "rate", parseFloat(e.target.value) || 0)
                    }
                  />
                </TableCell>
                <TableCell>
                  <TextField
                    type="number"
                    size="small"
                    value={item.quantity}
                    onChange={(e) =>
                      updateItem(
                        index,
                        "quantity",
                        parseFloat(e.target.value) || 0
                      )
                    }
                  />
                </TableCell>
                <TableCell>{(item.total_amount || 0).toFixed(2)}</TableCell>
                <TableCell>
                  <IconButton onClick={() => deleteItem(index)} color="error">
                    <DeleteIcon />
                  </IconButton>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Typography variant="h6" sx={{ textAlign: "right", mb: 3 }}>
        Total: {totalAmount.toFixed(2)}
      </Typography>

      <Box sx={{ display: "flex", justifyContent: "space-between" }}>
        <Button onClick={onBack}>Back</Button>
        <Button variant="contained" onClick={() => onComplete(boqItems)}>
          Next
        </Button>
      </Box>

      <Dialog
        open={searchDialogOpen}
        onClose={() => setSearchDialogOpen(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>Search SSR</DialogTitle>
        <DialogContent>
          <Box sx={{ display: "flex", mt: 1 }}>
            <TextField
              fullWidth
              size="small"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search..."
              onKeyDown={(e) => e.key === "Enter" && handleSearchSSR()}
            />
            <Button onClick={handleSearchSSR} sx={{ ml: 1 }} disabled={loading}>
              <SearchIcon />
            </Button>
          </Box>
          <List>
            {searchResults.map((item) => (
              <ListItemButton
                key={item.id}
                onClick={() => addSSRItem(item)}
              >
                <ListItemText
                  primary={item.item_code}
                  secondary={item.description}
                />
                <Typography>
                  {item.rate} / {item.unit}
                </Typography>
              </ListItemButton>
            ))}
          </List>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setSearchDialogOpen(false)}>Close</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default Step3BOQBuilder;

```

### File: `frontend/src/legacy/EstimateWizard/Step4Review.tsx`

```tsx
import React from "react";
import {
  Box, Button, Typography, Paper, Grid, Divider,
} from "@mui/material";

interface Step4ReviewProps {
  estimate: any;
  onSubmit: () => void;
  onBack: () => void;
  loading: boolean;
}

const Step4Review: React.FC<Step4ReviewProps> = ({
  estimate,
  onSubmit,
  onBack,
  loading,
}) => (
  <Box>
    <Typography variant="h6" gutterBottom>
      Review Estimate
    </Typography>
    <Paper sx={{ p: 2, mb: 3 }}>
      <Grid container spacing={2}>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Title</Typography>
          <Typography>{estimate.title}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Department</Typography>
          <Typography>{estimate.department}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Location</Typography>
          <Typography>{estimate.location}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2">Type</Typography>
          <Typography>{estimate.estimate_type}</Typography>
        </Grid>
      </Grid>

      <Divider sx={{ my: 2 }} />

      <Typography variant="subtitle1" gutterBottom>
        BOQ Summary
      </Typography>
      <Typography>
        Total Items: {estimate.boq_items?.length || 0}
      </Typography>
      <Typography variant="h6" color="primary">
        Estimated Amount:{" "}
        {estimate.boq_items
          ?.reduce(
            (acc: number, item: any) => acc + (item.total_amount || 0),
            0
          )
          .toFixed(2)}
      </Typography>
    </Paper>

    <Box sx={{ display: "flex", justifyContent: "space-between" }}>
      <Button onClick={onBack}>Back</Button>
      <Button
        variant="contained"
        color="success"
        onClick={onSubmit}
        disabled={loading}
      >
        {loading ? "Submitting..." : "Confirm & Create Estimate"}
      </Button>
    </Box>
  </Box>
);

export default Step4Review;

```

### File: `frontend/src/legacy/Layout.tsx`

```tsx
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

```

### File: `frontend/src/legacy/SSR/SSRVersionDetails.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box, Paper, Typography, Button, Divider, List, ListItem, ListItemText,
  Chip, Alert, CircularProgress, Dialog, DialogTitle, DialogContent, DialogActions
} from '@mui/material';
import {
  CheckCircle as CheckCircleIcon,
  Error as ErrorIcon,
  History as HistoryIcon,
  Shield as ShieldIcon,
  Assessment as AssessmentIcon
} from '@mui/icons-material';
import { ssrApi } from '../../services/ssrApi';
import { SSRVersion } from '../../types/ssr';

interface SSRVersionDetailsProps {
  version: SSRVersion;
  onUpdate: () => void;
}

const SSRVersionDetails: React.FC<SSRVersionDetailsProps> = ({ version, onUpdate }) => {
  const [loading, setLoading] = useState(false);
  const [impactData, setImpactData] = useState<any>(null);
  const [showImpact, setShowImpact] = useState(false);
  const [integrityStatus, setIntegrityStatus] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleActivate = async () => {
    setLoading(true);
    try {
      const res = await ssrApi.activateVersion(version.id);
      setImpactData(res.data.impact);
      setShowImpact(true);
      onUpdate();
    } catch (e: any) {
      setError(e.response?.data?.error || 'Failed to activate version');
    } finally {
      setLoading(false);
    }
  };

  const handleVerifyIntegrity = async () => {
    setLoading(true);
    try {
      const res = await ssrApi.verifyVersionIntegrity(version.id);
      setIntegrityStatus(res.data);
    } catch (e: any) {
      setError('Integrity check failed');
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'active': return 'success';
      case 'archived': return 'warning';
      case 'draft': return 'default';
      default: return 'error';
    }
  };

  return (
    <Box sx={{ mt: 3 }}>
      <Paper sx={{ p: 3, borderLeft: 6, borderColor: 'primary.main' }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
          <Box>
            <Typography variant="h5" gutterBottom>
              {version.name}
              <Chip 
                label={version.status_display} 
                color={getStatusColor(version.status) as any}
                size="small"
                sx={{ ml: 2 }}
              />
            </Typography>
            <Typography color="textSecondary">
              Version: {version.version_number} | Department: {version.department}
            </Typography>
          </Box>
          <Box>
            {version.status === 'draft' && (
              <Button 
                variant="contained" 
                startIcon={<CheckCircleIcon />}
                onClick={handleActivate}
                disabled={loading}
              >
                Activate Version
              </Button>
            )}
            {version.status === 'active' && (
              <Button 
                variant="outlined" 
                startIcon={<ShieldIcon />}
                onClick={handleVerifyIntegrity}
                disabled={loading}
                sx={{ ml: 1 }}
              >
                Verify Integrity
              </Button>
            )}
          </Box>
        </Box>

        <Divider sx={{ my: 2 }} />

        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

        {integrityStatus && (
          <Alert 
            severity={integrityStatus.is_valid ? "success" : "error"} 
            sx={{ mb: 2 }}
            icon={integrityStatus.is_valid ? <CheckCircleIcon /> : <ErrorIcon />}
          >
            {integrityStatus.message}
            <Typography variant="caption" display="block">
              Checksum: {integrityStatus.checksum}
            </Typography>
          </Alert>
        )}

        <Box sx={{ display: 'flex', gap: 4 }}>
          <Box>
            <Typography variant="subtitle2" color="textSecondary">Effective From</Typography>
            <Typography>{new Date(version.effective_from).toLocaleDateString()}</Typography>
          </Box>
          <Box>
            <Typography variant="subtitle2" color="textSecondary">Total Items</Typography>
            <Typography>{version.total_items}</Typography>
          </Box>
          <Box>
            <Typography variant="subtitle2" color="textSecondary">UUID</Typography>
            <Typography variant="caption">{version.uuid}</Typography>
          </Box>
        </Box>
      </Paper>

      {/* Impact Analysis Dialog */}
      <Dialog open={showImpact} onClose={() => setShowImpact(false)} maxWidth="sm" fullWidth>
        <DialogTitle>
          <AssessmentIcon sx={{ mr: 1, verticalAlign: 'middle' }} /> 
          Activation Impact Analysis
        </DialogTitle>
        <DialogContent>
          {impactData && (
            <Box>
              <Alert severity="info" sx={{ mb: 2 }}>
                Version activated successfully. Analysis of affected estimates below.
              </Alert>
              <List>
                <ListItem>
                  <ListItemText 
                    primary="Affected Estimates" 
                    secondary={`${impactData.affected_estimates} estimates are linked to the previous version.`} 
                  />
                </ListItem>
                <ListItem>
                  <ListItemText 
                    primary="Average Rate Change" 
                    secondary={`${impactData.rate_changes.average_change_percentage?.toFixed(2)}%`} 
                  />
                </ListItem>
                {impactData.recommendations.map((rec: string, i: number) => (
                  <ListItem key={i}>
                    <ListItemText primary="Recommendation" secondary={rec} />
                  </ListItem>
                ))}
              </List>
            </Box>
          )}
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setShowImpact(false)}>Close</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default SSRVersionDetails;

```

### File: `frontend/src/legacy/SSR/SSRVersionManager.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import {
  Box, Paper, Typography, Button, Dialog, DialogTitle, DialogContent,
  DialogActions, TextField, FormControl, InputLabel, Select, MenuItem,
  Alert, Chip, Grid
} from '@mui/material';
import { Add as AddIcon, History as HistoryIcon } from '@mui/icons-material';
import { ssrApi } from '../../services/ssrApi';

interface SSRVersionManagerProps {
  open: boolean;
  onClose: () => void;
  onVersionCreated: () => void;
}

const SSRVersionManager: React.FC<SSRVersionManagerProps> = ({ open, onClose, onVersionCreated }) => {
  const [sourceVersion, setSourceVersion] = useState('');
  const [newVersionName, setNewVersionName] = useState('');
  const [newVersionNumber, setNewVersionNumber] = useState('');
  const [effectiveFrom, setEffectiveFrom] = useState('');
  const [department, setDepartment] = useState('');
  const [scheduleType, setScheduleType] = useState('ssr');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [availableVersions, setAvailableVersions] = useState<any[]>([]);

  useEffect(() => { if (open) loadVersions(); }, [open]);

  const loadVersions = async () => {
    try {
      const res = await ssrApi.getAvailableVersions();
      setAvailableVersions(res.data.data);
    } catch (e) { setError('Failed to load versions'); }
  };

  const handleCreate = async () => {
    if (!sourceVersion || !newVersionName || !newVersionNumber || !effectiveFrom) {
      setError('Required fields missing');
      return;
    }
    setLoading(true);
    try {
      const versionCode = `${scheduleType}_${newVersionNumber}_${department}`.toLowerCase().replace(/\s+/g, '_');
      await ssrApi.createVersionRevision(Number(sourceVersion), {
        name: newVersionName, version_number: newVersionNumber, version_code: versionCode,
        effective_from: effectiveFrom, department, schedule_type: scheduleType
      });
      onVersionCreated();
      onClose();
    } catch (e: any) { setError(e.response?.data?.error || 'Failed'); }
    finally { setLoading(false); }
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle><HistoryIcon sx={{ mr: 1, verticalAlign: 'middle' }} /> New SSR Version</DialogTitle>
      <DialogContent sx={{ pt: 2 }}>
        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
        <Grid container spacing={2}>
          <Grid item xs={12}><FormControl fullWidth><InputLabel>Source</InputLabel><Select value={sourceVersion} onChange={e => setSourceVersion(e.target.value)} label="Source">{availableVersions.map(v => <MenuItem key={v.id} value={v.id}>{v.name} ({v.version_number})</MenuItem>)}</Select></FormControl></Grid>
          <Grid item xs={6}><TextField fullWidth label="Name" value={newVersionName} onChange={e => setNewVersionName(e.target.value)} /></Grid>
          <Grid item xs={6}><TextField fullWidth label="Number" value={newVersionNumber} onChange={e => setNewVersionNumber(e.target.value)} /></Grid>
          <Grid item xs={6}><TextField fullWidth type="date" label="From" value={effectiveFrom} onChange={e => setEffectiveFrom(e.target.value)} InputLabelProps={{ shrink: true }} /></Grid>
          <Grid item xs={6}><TextField fullWidth label="Dept" value={department} onChange={e => setDepartment(e.target.value)} /></Grid>
        </Grid>
      </DialogContent>
      <DialogActions><Button onClick={onClose}>Cancel</Button><Button onClick={handleCreate} variant="contained" disabled={loading} startIcon={<AddIcon />}>Create</Button></DialogActions>
    </Dialog>
  );
};

export default SSRVersionManager;

```

### File: `frontend/src/legacy/SSRExplorer/ExcelSheetView.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import {
  Box,
  Paper,
  Typography,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TablePagination,
  CircularProgress,
  Chip
} from '@mui/material';
import { ssrApi } from '../../services/ssrApi';
import { SSRSheet, SSRSourceFile, SSRRow } from '../../types/ssr';

interface ExcelSheetViewProps {
  sheet: SSRSheet;
  sourceFile: SSRSourceFile;
}

const ExcelSheetView: React.FC<ExcelSheetViewProps> = ({ sheet, sourceFile }) => {
  const [rows, setRows] = useState<SSRRow[]>([]);
  const [loading, setLoading] = useState(false);
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(50);

  useEffect(() => {
    const loadSheetData = async () => {
      try {
        setLoading(true);
        const response = await ssrApi.explorer.sheetData(sheet.id);
        setRows(response.rows);
      } catch (error) {
        console.error('Failed to load sheet data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadSheetData();
  }, [sheet.id]);

  const handleChangePage = (event: unknown, newPage: number) => {
    setPage(newPage);
  };

  const handleChangeRowsPerPage = (event: React.ChangeEvent<HTMLInputElement>) => {
    setRowsPerPage(parseInt(event.target.value, 10));
    setPage(0);
  };

  const paginatedRows = rows.slice(page * rowsPerPage, page * rowsPerPage + rowsPerPage);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight={400}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
        <Typography variant="h6" gutterBottom>
          {sheet.sheet_name}
        </Typography>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
          <Chip label={`Rows: ${sheet.max_row}`} size="small" />
          <Chip label={`Columns: ${sheet.max_column}`} size="small" />
          {sheet.has_merged_cells && <Chip label="Merged Cells" size="small" />}
        </Box>
      </Box>

      <TableContainer component={Paper} sx={{ maxHeight: 600 }}>
        <Table stickyHeader size="small">
          <TableHead>
            <TableRow>
              <TableCell>#</TableCell>
              {paginatedRows[0]?.cells?.map((cell: any, index: number) => (
                <TableCell key={index} sx={{ fontWeight: 'bold' }}>
                  Col {index + 1}
                </TableCell>
              ))}
            </TableRow>
          </TableHead>
          <TableBody>
            {paginatedRows.map((row) => (
              <TableRow key={row.id}>
                <TableCell sx={{ fontWeight: 'bold', bgcolor: 'grey.100' }}>
                  {row.row_index + 1}
                </TableCell>
                {row.cells?.map((cell: any, cellIndex: number) => (
                  <TableCell
                    key={cellIndex}
                    sx={{
                      bgcolor: cell.is_merged ? 'action.hover' : 'inherit',
                      fontStyle: cell.data_type === 'formula' ? 'italic' : 'normal'
                    }}
                  >
                    {cell.value}
                  </TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <TablePagination
        rowsPerPageOptions={[10, 25, 50, 100]}
        component="div"
        count={rows.length}
        rowsPerPage={rowsPerPage}
        page={page}
        onPageChange={handleChangePage}
        onRowsPerPageChange={handleChangeRowsPerPage}
      />
    </Box>
  );
};

export default ExcelSheetView;

```

### File: `frontend/src/legacy/SSRExplorer/PDFPageView.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Paper,
  Typography,
  Tabs,
  Tab,
  Chip,
  Divider
} from '@mui/material';
import ReactMarkdown from 'react-markdown';
import { SSRMarkdownPage, SSRSourceFile } from '../../types/ssr';

interface PDFPageViewProps {
  page: SSRMarkdownPage;
  sourceFile: SSRSourceFile;
}

const PDFPageView: React.FC<PDFPageViewProps> = ({ page, sourceFile }) => {
  const [activeTab, setActiveTab] = useState(0);

  return (
    <Box>
      <Box sx={{ p: 2, borderBottom: 1, borderColor: 'divider' }}>
        <Typography variant="h6" gutterBottom>
          Page {page.page_number}
        </Typography>
        <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 1 }}>
          <Chip label={`OCR Confidence: ${(page.ocr_confidence * 100).toFixed(1)}%`} size="small" />
          {page.has_table && <Chip label="Contains Tables" size="small" />}
          {page.is_continuation && <Chip label="Continuation" size="small" />}
        </Box>
      </Box>

      <Tabs value={activeTab} onChange={(_, newValue) => setActiveTab(newValue)} sx={{ mb: 2 }}>
        <Tab label="Markdown View" />
        <Tab label="Raw Text" />
        <Tab label="Tables" />
      </Tabs>

      <Paper sx={{ p: 3, maxHeight: 600, overflow: 'auto' }}>
        {activeTab === 0 && (
          <Box sx={{ fontFamily: 'monospace', fontSize: '0.9rem' }}>
            <ReactMarkdown>{page.markdown_content}</ReactMarkdown>
          </Box>
        )}

        {activeTab === 1 && (
          <Box sx={{ whiteSpace: 'pre-wrap', fontFamily: 'monospace', fontSize: '0.9rem' }}>
            {page.text_content}
          </Box>
        )}

        {activeTab === 2 && page.table_data && page.table_data.length > 0 && (
          <Box>
            <Typography variant="subtitle1" gutterBottom>
              Extracted Tables ({page.table_data.length})
            </Typography>
            {page.table_data.map((table: any, index: number) => (
              <Box key={index} sx={{ mb: 3 }}>
                <Typography variant="subtitle2" gutterBottom>
                  Table {index + 1}
                </Typography>
                <Box
                  component="pre"
                  sx={{
                    p: 1,
                    bgcolor: 'grey.100',
                    borderRadius: 1,
                    overflow: 'auto',
                    fontSize: '0.8rem'
                  }}
                >
                  {JSON.stringify(table, null, 2)}
                </Box>
                <Divider sx={{ my: 2 }} />
              </Box>
            ))}
          </Box>
        )}
      </Paper>
    </Box>
  );
};

export default PDFPageView;

```

### File: `frontend/src/legacy/SSRExplorer/SearchResults.tsx`

```tsx
import React from 'react';
import { Box, Typography, List, ListItem, ListItemText } from '@mui/material';

interface SearchResultsProps {
  results: any;
  onItemSelect: (item: any) => void;
}

const SearchResults: React.FC<SearchResultsProps> = ({ results }) => {
  return (
    <Box>
      <Typography variant="h6">Search Results</Typography>
      <List>
        {results?.cells?.map((cell: any) => (
          <ListItem key={cell.id}>
            <ListItemText primary={cell.value} secondary={`Row ${cell.row?.row_index}`} />
          </ListItem>
        ))}
      </List>
    </Box>
  );
};

export default SearchResults;

```

### File: `frontend/src/legacy/SSRExplorer/SourceFileList.tsx`

```tsx
import React from 'react';
import { List, ListItem, ListItemText, Typography, CircularProgress, Box } from '@mui/material';
import { SSRSourceFile, SSRSheet, SSRMarkdownPage } from '../../types/ssr';

interface SourceFileListProps {
  files: SSRSourceFile[];
  selectedFile: SSRSourceFile | null;
  onFileSelect: (file: SSRSourceFile) => void;
  onSheetSelect: (sheet: SSRSheet) => void;
  onPageSelect: (page: SSRMarkdownPage) => void;
  loading: boolean;
}

const SourceFileList: React.FC<SourceFileListProps> = ({ files, selectedFile, onFileSelect, loading }) => {
  if (loading) return <CircularProgress />;
  return (
    <List>
      {files.map(file => (
        <ListItem button key={file.id} selected={selectedFile?.id === file.id} onClick={() => onFileSelect(file)}>
          <ListItemText primary={file.file_name} secondary={file.file_type} />
        </ListItem>
      ))}
    </List>
  );
};

export default SourceFileList;

```

### File: `frontend/src/legacy/SSRExplorer/SSRExplorer.tsx`

```tsx
import React, { useState, useEffect, useCallback } from 'react';
import {
  Box,
  Tabs,
  Tab,
  Paper,
  Typography,
  CircularProgress,
  Alert,
  Grid,
  TextField,
  IconButton
} from '@mui/material';
import {
  Search as SearchIcon,
  Refresh as RefreshIcon
} from '@mui/icons-material';
import { ssrApi } from '../../services/ssrApi';
import { SSRSourceFile, SSRSheet, SSRMarkdownPage } from '../../types/ssr';
import SourceFileList from './SourceFileList';
import ExcelSheetView from './ExcelSheetView';
import PDFPageView from './PDFPageView';
import SearchResults from './SearchResults';

const SSRExplorer: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [selectedFile, setSelectedFile] = useState<SSRSourceFile | null>(null);
  const [selectedSheet, setSelectedSheet] = useState<SSRSheet | null>(null);
  const [selectedPage, setSelectedPage] = useState<SSRMarkdownPage | null>(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadSourceFiles = useCallback(async () => {
    try {
      setLoading(true);
      const response = await ssrApi.explorer.sourceFiles();
      setSourceFiles(response.data);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Failed to load source files');
    } finally {
      setLoading(false);
    }
  }, []);

  const handleSearch = async () => {
    if (!searchQuery.trim()) return;

    try {
      setLoading(true);
      const params: any = { q: searchQuery };
      if (selectedFile) params.source_file_id = selectedFile.id;
      if (selectedSheet) params.sheet_id = selectedSheet.id;
      if (selectedPage) params.page_id = selectedPage.id;

      const response = await ssrApi.explorer.search(params);
      setSearchResults(response.results);
      setActiveTab(1);
    } catch (err: any) {
      setError(err.response?.data?.error || 'Search failed');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadSourceFiles();
  }, [loadSourceFiles]);

  const handleFileSelect = (file: SSRSourceFile) => {
    setSelectedFile(file);
    setSelectedSheet(null);
    setSelectedPage(null);
    setSearchResults(null);
  };

  const handleSheetSelect = (sheet: SSRSheet) => {
    setSelectedSheet(sheet);
    setSelectedPage(null);
  };

  const handlePageSelect = (page: SSRMarkdownPage) => {
    setSelectedPage(page);
    setSelectedSheet(null);
  };

  const renderContent = () => {
    if (activeTab === 1 && searchResults) {
      return (
        <SearchResults
          results={searchResults}
          onItemSelect={(item: any) => {
            console.log('Selected item:', item);
          }}
        />
      );
    }

    if (selectedFile) {
      if (selectedFile.file_type === 'excel' && selectedSheet) {
        return (
          <ExcelSheetView
            sheet={selectedSheet}
            sourceFile={selectedFile}
          />
        );
      } else if (selectedFile.file_type === 'pdf' && selectedPage) {
        return (
          <PDFPageView
            page={selectedPage}
            sourceFile={selectedFile}
          />
        );
      } else {
        return (
          <Box p={3}>
            <Typography variant="h6" gutterBottom>
              {selectedFile.file_name}
            </Typography>
            <Typography color="textSecondary">
              Select a {selectedFile.file_type === 'excel' ? 'sheet' : 'page'} to view content
            </Typography>
          </Box>
        );
      }
    }

    return (
      <Box p={3}>
        <Typography variant="h6" gutterBottom>
          SSR Explorer
        </Typography>
        <Typography color="textSecondary">
          Select a source file to explore its content
        </Typography>
      </Box>
    );
  };

  return (
    <Box sx={{ flexGrow: 1, p: 2 }}>
      <Grid container spacing={2}>
        <Grid item xs={12}>
          <Paper sx={{ p: 2 }}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <TextField
                placeholder="Search across SSR content..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
                sx={{ flexGrow: 1, mr: 1 }}
                size="small"
              />
              <IconButton onClick={handleSearch} disabled={!searchQuery.trim()}>
                <SearchIcon />
              </IconButton>
              <IconButton onClick={loadSourceFiles}>
                <RefreshIcon />
              </IconButton>
            </Box>

            <Tabs value={activeTab} onChange={(_, newValue) => setActiveTab(newValue)}>
              <Tab label="Files" />
              <Tab label="Search Results" />
            </Tabs>
          </Paper>
        </Grid>

        <Grid item xs={3}>
          <SourceFileList
            files={sourceFiles}
            selectedFile={selectedFile}
            onFileSelect={handleFileSelect}
            onSheetSelect={handleSheetSelect}
            onPageSelect={handlePageSelect}
            loading={loading}
          />
        </Grid>

        <Grid item xs={9}>
          <Paper sx={{ p: 2, minHeight: 600 }}>
            {error && (
              <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
                {error}
              </Alert>
            )}

            {loading ? (
              <Box display="flex" justifyContent="center" alignItems="center" minHeight={400}>
                <CircularProgress />
              </Box>
            ) : (
              renderContent()
            )}
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default SSRExplorer;

```

### File: `frontend/src/legacy/Workflow/ApprovalDashboard.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import {
  Box,
  Paper,
  Typography,
  Tabs,
  Tab,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Chip,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Alert
} from '@mui/material';
import {
  Check as ApproveIcon,
  Close as RejectIcon,
  Visibility as ViewIcon
} from '@mui/icons-material';
import { workflowApi } from '../../services/workflowApi';

interface ApprovalItem {
  id: number;
  workflow_name: string;
  content_type_name: string;
  object_id: number;
  current_status: string;
  submitted_at: string;
  remarks: string;
}

const ApprovalDashboard: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [approvals, setApprovals] = useState<ApprovalItem[]>([]);
  const [selectedApproval, setSelectedApproval] = useState<ApprovalItem | null>(null);
  const [decisionDialogOpen, setDecisionDialogOpen] = useState(false);
  const [decision, setDecision] = useState<'approved' | 'rejected' | 'return'>('approved');
  const [remarks, setRemarks] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadApprovals();
  }, [activeTab]);

  const loadApprovals = async () => {
    try {
      const status = activeTab === 0 ? 'pending' : 'all';
      const response = await workflowApi.getMyApprovals(status);
      setApprovals(response.data || []);
    } catch (err: any) {
      setError('Failed to load approvals');
    }
  };

  const handleDecision = (approval: ApprovalItem, d: 'approved' | 'rejected' | 'return') => {
    setSelectedApproval(approval);
    setDecision(d);
    setRemarks('');
    setDecisionDialogOpen(true);
  };

  const submitDecision = async () => {
    if (!selectedApproval) return;
    try {
      setLoading(true);
      await workflowApi.processApproval(selectedApproval.id, decision, remarks);
      setDecisionDialogOpen(false);
      setSelectedApproval(null);
      loadApprovals();
    } catch (err: any) {
      setError('Failed to process decision');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" gutterBottom>Approval Dashboard</Typography>
      <Paper sx={{ mb: 3 }}>
        <Tabs value={activeTab} onChange={(_, v) => setActiveTab(v)}>
          <Tab label="Pending" />
          <Tab label="History" />
        </Tabs>
      </Paper>
      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Workflow</TableCell>
              <TableCell>Object</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Submitted</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {approvals.map((item) => (
              <TableRow key={item.id}>
                <TableCell>{item.workflow_name}</TableCell>
                <TableCell>{item.content_type_name} #{item.object_id}</TableCell>
                <TableCell><Chip label={item.current_status} color={item.current_status === 'pending' ? 'warning' : 'success'} size="small" /></TableCell>
                <TableCell>{new Date(item.submitted_at).toLocaleDateString()}</TableCell>
                <TableCell>
                  {item.current_status === 'pending' && (
                    <Box sx={{ display: 'flex', gap: 1 }}>
                      <Button size="small" color="success" onClick={() => handleDecision(item, 'approved')}><ApproveIcon /></Button>
                      <Button size="small" color="error" onClick={() => handleDecision(item, 'rejected')}><RejectIcon /></Button>
                    </Box>
                  )}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      <Dialog open={decisionDialogOpen} onClose={() => setDecisionDialogOpen(false)}>
        <DialogTitle>Process Approval</DialogTitle>
        <DialogContent>
          <Typography sx={{ mt: 1 }}>Decision: {decision}</Typography>
          <TextField fullWidth multiline rows={3} label="Remarks" value={remarks} onChange={(e) => setRemarks(e.target.value)} sx={{ mt: 2 }} />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setDecisionDialogOpen(false)}>Cancel</Button>
          <Button variant="contained" onClick={submitDecision} disabled={loading}>Confirm</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default ApprovalDashboard;

```

### File: `frontend/src/main.tsx`

```tsx
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

```

### File: `frontend/src/pages/analytics/AnalyticsPage.tsx`

```tsx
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

```

### File: `frontend/src/pages/auth/LoginPage.tsx`

```tsx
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

```

### File: `frontend/src/pages/billing/MeasurementBookPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  TextField,
  Stack,
  Alert,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
} from '@mui/material';
import { Delete as DeleteIcon } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingApi } from '../../services/billingApi';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { MeasurementBook, WorkOrder } from '../../types/billing';

interface MBItemEntry {
  work_order_item_id: number;
  current_quantity: number;
  location: string;
  item_number: string;
  description: string;
  unit: string;
  estimated_quantity: number;
  previous_billed: number;
}

const MeasurementBookPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedWorkOrderId, setSelectedWorkOrderId] = useState<number | null>(null);
  const [mbItems, setMbItems] = useState<MBItemEntry[]>([]);
  const [showCreateForm, setShowCreateForm] = useState(false);

  const { data: workOrders } = useQuery({
    queryKey: ['work-orders'],
    queryFn: () => tenderApi.getWorkOrders({ limit: 50 }),
  });

  const { data: measurementBooks, isLoading } = useQuery({
    queryKey: ['measurement-books'],
    queryFn: () => billingApi.getMeasurementBooks({ limit: 50 }),
  });

  const createMBMutation = useMutation({
    mutationFn: () => {
      if (!selectedWorkOrderId) throw new Error('Select a work order');
      return billingApi.createMeasurementBook(selectedWorkOrderId, {
        period_from: new Date().toISOString().split('T')[0],
        period_to: new Date().toISOString().split('T')[0],
        items: mbItems.map((item) => ({
          work_order_item_id: item.work_order_item_id,
          current_quantity: item.current_quantity,
          location: item.location,
        })),
      });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['measurement-books'] });
      setShowCreateForm(false);
      setMbItems([]);
    },
  });

  const mbColumns = [
    { id: 'mb_number', label: 'MB #', width: 140 },
    { id: 'work_order', label: 'Work Order', width: 120 },
    {
      id: 'total_amount',
      label: 'Amount',
      align: 'right' as const,
      width: 130,
      render: (row: MeasurementBook) => `₹${(row.total_amount || 0).toLocaleString()}`,
    },
    {
      id: 'status',
      label: 'Status',
      width: 110,
      render: (row: MeasurementBook) => <StatusChip status={row.status} />,
    },
    {
      id: 'mb_date',
      label: 'Date',
      width: 120,
      render: (row: MeasurementBook) =>
        row.mb_date ? new Date(row.mb_date).toLocaleDateString() : '—',
    },
  ];

  const handleQuantityChange = (index: number, value: number) => {
    setMbItems((prev) =>
      prev.map((item, i) => {
        if (i !== index) return item;
        return {
          ...item,
          current_quantity: value,
        };
      })
    );
  };

  return (
    <Box>
      <PageHeader
        title="Measurement Books"
        subtitle="Create and manage measurement books for work orders"
        breadcrumbs={[{ label: 'Billing' }, { label: 'Measurement Books' }]}
        actions={
          <Button variant="contained" onClick={() => setShowCreateForm(true)}>
            Create MB
          </Button>
        }
      />

      {showCreateForm && (
        <Card variant="outlined" sx={{ mb: 3 }}>
          <CardContent>
            <Typography variant="subtitle2" gutterBottom>Create Measurement Book</Typography>

            <FormControl size="small" fullWidth sx={{ mb: 2, mt: 1 }}>
              <InputLabel>Select Work Order</InputLabel>
              <Select
                value={selectedWorkOrderId ?? ''}
                label="Select Work Order"
                onChange={(e) => setSelectedWorkOrderId(Number(e.target.value))}
              >
                {(workOrders || []).map((wo: WorkOrder) => (
                  <MenuItem key={wo.id} value={wo.id}>
                    {wo.work_order_number} — ₹{(wo.work_order_amount || 0).toLocaleString()}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>

            {mbItems.length > 0 && (
              <TableContainer component={Paper} variant="outlined" sx={{ mb: 2 }}>
                <Table size="small">
                  <TableHead>
                    <TableRow>
                      <TableCell>Item</TableCell>
                      <TableCell>Unit</TableCell>
                      <TableCell align="right">Est. Qty</TableCell>
                      <TableCell align="right">Prev. Billed</TableCell>
                      <TableCell align="right">Current Qty</TableCell>
                      <TableCell align="right">Cumulative</TableCell>
                      <TableCell width={40} />
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {mbItems.map((item, idx) => {
                      const cumulative = item.previous_billed + item.current_quantity;
                      const isOverbilling = cumulative > item.estimated_quantity;
                      return (
                        <TableRow key={idx} sx={{ bgcolor: isOverbilling ? '#fff8e1' : undefined }}>
                          <TableCell>{item.description}</TableCell>
                          <TableCell>{item.unit}</TableCell>
                          <TableCell align="right">{item.estimated_quantity}</TableCell>
                          <TableCell align="right">{item.previous_billed}</TableCell>
                          <TableCell>
                            <TextField
                              size="small"
                              type="number"
                              variant="standard"
                              value={item.current_quantity}
                              onChange={(e) => handleQuantityChange(idx, Number(e.target.value))}
                              sx={{ width: 80 }}
                              inputProps={{ style: { textAlign: 'right' }, min: 0.001, step: 0.001 }}
                              error={isOverbilling}
                            />
                          </TableCell>
                          <TableCell align="right">
                            <Typography
                              variant="body2"
                              color={isOverbilling ? 'error' : 'text.primary'}
                              fontWeight={isOverbilling ? 600 : 400}
                            >
                              {cumulative.toFixed(3)}
                            </Typography>
                          </TableCell>
                          <TableCell>
                            <IconButton size="small" onClick={() => setMbItems((prev) => prev.filter((_, i) => i !== idx))}>
                              <DeleteIcon fontSize="small" />
                            </IconButton>
                          </TableCell>
                        </TableRow>
                      );
                    })}
                  </TableBody>
                </Table>
              </TableContainer>
            )}

            {mbItems.some((item) => item.previous_billed + item.current_quantity > item.estimated_quantity) && (
              <Alert severity="error" sx={{ mb: 2 }}>
                Over-billing detected! Cumulative quantity exceeds estimated quantity for one or more items.
              </Alert>
            )}

            <Stack direction="row" spacing={1}>
              <Button
                variant="contained"
                onClick={() => createMBMutation.mutate()}
                disabled={
                  !selectedWorkOrderId ||
                  mbItems.length === 0 ||
                  mbItems.some((item) => item.current_quantity <= 0) ||
                  createMBMutation.isPending
                }
              >
                {createMBMutation.isPending ? 'Creating...' : 'Create Measurement Book'}
              </Button>
              <Button variant="outlined" onClick={() => setShowCreateForm(false)}>
                Cancel
              </Button>
            </Stack>
          </CardContent>
        </Card>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={mbColumns}
          data={measurementBooks || []}
          keyExtractor={(row) => row.id}
        />
      )}
    </Box>
  );
};

export default MeasurementBookPage;

```

### File: `frontend/src/pages/billing/RABillPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  Button,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Stack,
  Alert,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { billingApi } from '../../services/billingApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { RABill } from '../../types/billing';

const RABillPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedMBId, setSelectedMBId] = useState<number | null>(null);

  const { data: raBills, isLoading } = useQuery({
    queryKey: ['ra-bills'],
    queryFn: () => billingApi.getRABills({ limit: 100 }),
  });

  const { data: measurementBooks } = useQuery({
    queryKey: ['mbs-for-ra'],
    queryFn: () => billingApi.getMeasurementBooks({ limit: 50 }),
  });

  const createRABillMutation = useMutation({
    mutationFn: () => {
      if (!selectedMBId) throw new Error('Select a measurement book');
      return billingApi.createRABill(selectedMBId);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ra-bills'] });
      setSelectedMBId(null);
    },
  });

  const columns = [
    { id: 'ra_bill_number', label: 'RA Bill #', width: 140 },
    { id: 'bill_period', label: 'Period', minWidth: 180, render: (row: RABill) => row.period_from && row.period_to ? `${row.period_from} to ${row.period_to}` : '—' },
    {
      id: 'gross_amount',
      label: 'Gross',
      align: 'right' as const,
      width: 120,
      render: (row: RABill) => `₹${(row.gross_amount || 0).toLocaleString()}`,
    },
    {
      id: 'deductions',
      label: 'Deductions',
      align: 'right' as const,
      width: 120,
      render: (row: RABill) => `₹${(row.deductions || 0).toLocaleString()}`,
    },
    {
      id: 'net_amount',
      label: 'Net Payable',
      align: 'right' as const,
      width: 130,
      render: (row: RABill) => (
        <Typography fontWeight={600} color="primary">
          ₹{(row.net_amount || 0).toLocaleString()}
        </Typography>
      ),
    },
    {
      id: 'status',
      label: 'Status',
      width: 110,
      render: (row: RABill) => <StatusChip status={row.status} />,
    },
  ];

  const approvedMBs = measurementBooks?.filter((mb) => mb.status === 'approved') || [];

  return (
    <Box>
      <PageHeader
        title="RA Bills"
        subtitle="Create Running Account bills from approved measurement books"
        breadcrumbs={[{ label: 'Billing' }, { label: 'RA Bills' }]}
        actions={
          <FormControl size="small" sx={{ minWidth: 250 }}>
            <InputLabel>Create from MB</InputLabel>
            <Select
              value={selectedMBId ?? ''}
              label="Create from MB"
              onChange={(e) => setSelectedMBId(Number(e.target.value))}
            >
              {approvedMBs.map((mb) => (
                <MenuItem key={mb.id} value={mb.id}>
                  {mb.mb_number} — ₹{(mb.total_amount || 0).toLocaleString()}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
        }
      />

      {selectedMBId && (
        <Card variant="outlined" sx={{ mb: 2, p: 2 }}>
          <Stack direction="row" spacing={2} alignItems="center">
            <Typography variant="body2">
              Create RA Bill from selected measurement book?
            </Typography>
            <Button
              variant="contained"
              size="small"
              onClick={() => createRABillMutation.mutate()}
              disabled={createRABillMutation.isPending}
            >
              {createRABillMutation.isPending ? 'Creating...' : 'Create RA Bill'}
            </Button>
            <Button variant="outlined" size="small" onClick={() => setSelectedMBId(null)}>
              Cancel
            </Button>
          </Stack>
        </Card>
      )}

      {createRABillMutation.isSuccess && (
        <Alert severity="success" sx={{ mb: 2 }}>
          RA Bill created successfully.
        </Alert>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={raBills || []}
          keyExtractor={(row) => row.id}
        />
      )}
    </Box>
  );
};

export default RABillPage;

```

### File: `frontend/src/pages/dashboard/DashboardPage.tsx`

```tsx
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

```

### File: `frontend/src/pages/documents/DocumentsPage.tsx`

```tsx
import React, { useState, useCallback } from 'react';
import {
  Box,
  Card,
  Button,
  LinearProgress,
  Alert,
} from '@mui/material';
import { CloudUpload as UploadIcon } from '@mui/icons-material';
import { useMutation } from '@tanstack/react-query';
import { documentApi } from '../../services/documentApi';
import PageHeader from '../../components/common/PageHeader';

const DocumentsPage: React.FC = () => {
  const [uploadStatus, setUploadStatus] = useState<string | null>(null);

  const uploadMutation = useMutation({
    mutationFn: async (file: File) => {
      setUploadStatus('uploading');
      const result = await documentApi.uploadDocument(file);
      setUploadStatus('uploaded');
      return result;
    },
    onSuccess: () => {
      setTimeout(() => setUploadStatus(null), 5000);
    },
    onError: () => {
      setUploadStatus('error');
    },
  });

  const handleFileSelect = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      uploadMutation.mutate(file);
    }
  }, [uploadMutation]);

  return (
    <Box>
      <PageHeader
        title="Documents"
        subtitle="Upload and manage project documents"
      />

      <Card variant="outlined" sx={{ p: 3, textAlign: 'center' }}>
        <Button
          variant="outlined"
          component="label"
          startIcon={<UploadIcon />}
          sx={{ height: 120, width: '100%', maxWidth: 400, border: '2px dashed', borderColor: 'divider' }}
          disabled={uploadMutation.isPending}
        >
          {uploadMutation.isPending ? 'Uploading...' : 'Click to upload a document (PDF)'}
          <input type="file" hidden accept=".pdf" onChange={handleFileSelect} />
        </Button>

        {uploadMutation.isPending && <LinearProgress sx={{ mt: 2, maxWidth: 400, mx: 'auto' }} />}

        {uploadStatus === 'uploaded' && (
          <Alert severity="success" sx={{ mt: 2, maxWidth: 400, mx: 'auto' }}>
            Document uploaded and processing started.
          </Alert>
        )}

        {uploadStatus === 'error' && (
          <Alert severity="error" sx={{ mt: 2, maxWidth: 400, mx: 'auto' }}>
            Upload failed. Please try again.
          </Alert>
        )}
      </Card>
    </Box>
  );
};

export default DocumentsPage;

```

### File: `frontend/src/pages/estimates/EstimateDetailPage.tsx`

```tsx
import React, { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Stack,
  Button,
  Alert,
  Divider,
  Paper,
  alpha,
  IconButton,
  Tooltip,
  Chip,
} from '@mui/material';
import { 
  Lock as LockIcon, 
  ArrowBack as BackIcon, 
  PrintOutlined as PrintIcon,
  ShareOutlined as ShareIcon,
  HistoryOutlined as HistoryIcon,
  VerifiedUserOutlined as VerifiedIcon,
  DescriptionOutlined as DocIcon,
  LocalShippingOutlined as LogisticsIcon,
  AccountTreeOutlined as WorkflowIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import type { ProjectEstimate, BOQItem } from '../../types/estimate';

const EstimateDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [lockDialogOpen, setLockDialogOpen] = useState(false);

  const { data: estimate, isLoading, isError, refetch } = useQuery({
    queryKey: ['estimate', id],
    queryFn: () => estimateApi.getEstimate(Number(id)),
    enabled: !!id,
  });

  const lockMutation = useMutation({
    mutationFn: () =>
      estimateApi.lockEstimate(Number(id), 'EE', 'Locking estimate after approval'),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['estimate', id] });
      setLockDialogOpen(false);
    },
  });

  if (isLoading) return <LoadingState />;
  if (isError || !estimate) return <ErrorState onRetry={() => refetch()} />;

  const boqColumns = [
    { id: 'item_number', label: 'Item #', width: 80, render: (row: BOQItem) => <Typography variant="caption" sx={{ fontWeight: 700 }}>{row.item_number}</Typography> },
    { id: 'description', label: 'Description', minWidth: 350, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontSize: '0.8125rem' }}>{row.description}</Typography> },
    { id: 'unit', label: 'Unit', width: 80 },
    { id: 'rate', label: 'Rate', align: 'right' as const, width: 120, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 600 }}>₹{row.rate?.toLocaleString()}</Typography> },
    { id: 'quantity', label: 'Quantity', align: 'right' as const, width: 100, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 600 }}>{row.quantity}</Typography> },
    { id: 'total_amount', label: 'Line Total', align: 'right' as const, width: 140, render: (row: BOQItem) => <Typography variant="body2" sx={{ fontWeight: 800, color: 'primary.main' }}>₹{row.total_amount?.toLocaleString()}</Typography> },
    {
      id: 'is_ssr_based',
      label: 'Origin',
      width: 100,
      render: (row: BOQItem) => row.is_ssr_based ? (
        <Chip label="SSR Master" size="small" sx={{ fontSize: '0.625rem', fontWeight: 800, backgroundColor: alpha('#2563eb', 0.1), color: 'primary.main' }} />
      ) : (
        <Chip label="Manual" size="small" sx={{ fontSize: '0.625rem', fontWeight: 800 }} />
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title={estimate.title}
        subtitle={`System ID: ${estimate.estimate_number} • Revision: v${estimate.version}`}
        breadcrumbs={[
          { label: 'Estimates', href: '/estimates' },
          { label: estimate.estimate_number },
        ]}
        actions={
          <Stack direction="row" spacing={1.5}>
            <Tooltip title="Export PDF">
              <IconButton size="small"><PrintIcon fontSize="small" /></IconButton>
            </Tooltip>
            <Tooltip title="Share Link">
              <IconButton size="small"><ShareIcon fontSize="small" /></IconButton>
            </Tooltip>
            {!estimate.is_locked && estimate.status === 'approved' && (
              <Button
                variant="contained"
                startIcon={<LockIcon />}
                onClick={() => setLockDialogOpen(true)}
                sx={{ borderRadius: 2 }}
              >
                Promote to Ledger
              </Button>
            )}
            <Button
              variant="outlined"
              startIcon={<BackIcon />}
              onClick={() => navigate('/estimates')}
              sx={{ borderRadius: 2 }}
            >
              Exit
            </Button>
          </Stack>
        }
      />

      {estimate.is_locked && (
        <Alert 
          severity="success" 
          icon={<VerifiedIcon />}
          sx={{ mb: 4, borderRadius: 3, border: '1px solid', borderColor: 'success.light' }}
        >
          <strong>Governance Active:</strong> This estimate is cryptographically locked in the InfraLedger. Any modifications require a formal revision chain.
        </Alert>
      )}

      <Grid container spacing={3} sx={{ mb: 4 }}>
        <Grid item xs={12} lg={8}>
          <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
            <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', backgroundColor: '#f8fafc', display: 'flex', alignItems: 'center', gap: 1.5 }}>
              <DocIcon color="primary" fontSize="small" />
              <Typography variant="subtitle2" sx={{ fontWeight: 800 }}>Project Specification</Typography>
            </Box>
            <CardContent sx={{ p: 3 }}>
              <Grid container spacing={4}>
                <Grid item xs={12} md={6}>
                  <Stack spacing={2.5}>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Departmental Jurisdiction</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.department || '—'}</Typography>
                    </Box>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Site Location</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.location || '—'}</Typography>
                    </Box>
                  </Stack>
                </Grid>
                <Grid item xs={12} md={6}>
                  <Stack spacing={2.5}>
                    <Box>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Execution Authority</Typography>
                      <Typography variant="body1" sx={{ fontWeight: 600 }}>{estimate.estimate_type} - Public Works</Typography>
                    </Box>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                       <Box>
                        <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Current Status</Typography>
                        <Box sx={{ mt: 0.5 }}>
                          <StatusChip status={estimate.status} label={estimate.status_display} />
                        </Box>
                      </Box>
                      <Divider orientation="vertical" flexItem sx={{ height: 40, my: 'auto' }} />
                      <Box>
                        <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, textTransform: 'uppercase' }}>Ledger Lock</Typography>
                        <Typography variant="body1" sx={{ fontWeight: 800, color: estimate.is_locked ? 'success.main' : 'warning.main' }}>
                          {estimate.is_locked ? 'VERIFIED' : 'PENDING'}
                        </Typography>
                      </Box>
                    </Box>
                  </Stack>
                </Grid>
              </Grid>
            </CardContent>
          </Paper>
        </Grid>

        <Grid item xs={12} lg={4}>
          <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden', height: '100%' }}>
             <Box sx={{ p: 3, borderBottom: '1px solid #e2e8f0', backgroundColor: '#f8fafc', display: 'flex', alignItems: 'center', gap: 1.5 }}>
              <HistoryIcon color="primary" fontSize="small" />
              <Typography variant="subtitle2" sx={{ fontWeight: 800 }}>Financial Summary</Typography>
            </Box>
            <CardContent sx={{ p: 3 }}>
              <Stack spacing={2}>
                {[
                  { label: 'Engineering Base', value: estimate.total_amount },
                  { label: 'Labour Welfare Cess', value: estimate.labour_cess },
                  { label: 'Goods & Services Tax', value: estimate.gst },
                  { label: 'Project Contingencies', value: estimate.contingency },
                  { label: 'Resource Royalty', value: estimate.royalty },
                ].map((row) => (
                  <Box key={row.label} sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography variant="body2" color="text.secondary">{row.label}</Typography>
                    <Typography variant="body2" sx={{ fontWeight: 500 }}>₹{(row.value || 0).toLocaleString()}</Typography>
                  </Box>
                ))}
                <Divider sx={{ my: 1 }} />
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end' }}>
                  <Typography variant="subtitle1" sx={{ fontWeight: 800 }}>Net Valuation</Typography>
                  <Typography variant="h5" color="primary" sx={{ fontWeight: 900 }}>
                    ₹{(estimate.net_amount || 0).toLocaleString()}
                  </Typography>
                </Box>
              </Stack>
            </CardContent>
          </Paper>
        </Grid>
      </Grid>

      <Box sx={{ mb: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <Typography variant="h6" sx={{ fontWeight: 800 }}>
          Bill of Quantities (BOQ) <Typography component="span" variant="caption" color="text.secondary">({estimate.boq_items?.length || 0} Registered Items)</Typography>
        </Typography>
        <Stack direction="row" spacing={1}>
           <Button size="small" startIcon={<LogisticsIcon />} variant="outlined" sx={{ borderRadius: 2 }}>Material Schedule</Button>
           <Button size="small" startIcon={<WorkflowIcon />} variant="outlined" sx={{ borderRadius: 2 }}>Audit Trail</Button>
        </Stack>
      </Box>

      <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
        <DataTable
          columns={boqColumns}
          data={estimate.boq_items || []}
          keyExtractor={(row) => row.id}
        />
      </Paper>

      <ConfirmDialog
        open={lockDialogOpen}
        title="Promote to Engineering Ledger"
        message="Locking this estimate will generate a cryptographically verifiable record in the system. The data will become immutable and serve as the baseline for the Tender process. Proceed with Ledger Promotion?"
        confirmLabel="Promote & Lock"
        confirmColor="primary"
        onConfirm={() => lockMutation.mutate()}
        onCancel={() => setLockDialogOpen(false)}
      />
    </Box>
  );
};

export default EstimateDetailPage;

```

### File: `frontend/src/pages/estimates/EstimateListPage.tsx`

```tsx
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Button, Paper, Typography, Stack, alpha } from '@mui/material';
import { 
  Add as AddIcon, 
  LockOutlined as LockIcon,
  Search as SearchIcon,
  FilterList as FilterIcon,
  DownloadOutlined as ExportIcon,
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { ProjectEstimate } from '../../types/estimate';

const EstimateListPage: React.FC = () => {
  const navigate = useNavigate();

  const { data: estimates, isLoading } = useQuery({
    queryKey: ['estimates'],
    queryFn: () => estimateApi.getEstimates({ limit: 100 }),
  });

  const columns = [
    { 
      id: 'estimate_number', 
      label: 'Estimate ID', 
      width: 140,
      render: (row: ProjectEstimate) => (
        <Typography variant="body2" sx={{ fontWeight: 800, color: 'primary.main', fontFamily: '"Roboto Mono", monospace', fontSize: '0.75rem' }}>
          {row.estimate_number}
        </Typography>
      )
    },
    { 
      id: 'title', 
      label: 'Project Title', 
      minWidth: 250,
      render: (row: ProjectEstimate) => (
        <Box>
          <Typography variant="body2" sx={{ fontWeight: 600 }}>{row.title}</Typography>
          <Typography variant="caption" color="text.secondary">{row.department}</Typography>
        </Box>
      )
    },
    { id: 'version', label: 'Rev', width: 60, align: 'center' as const, render: (row: ProjectEstimate) => `v${row.version}` },
    {
      id: 'total_amount',
      label: 'Base Val.',
      align: 'right' as const,
      width: 130,
      render: (row: ProjectEstimate) =>
        row.total_amount ? (
          <Typography variant="body2" sx={{ fontWeight: 500 }}>
            ₹{row.total_amount.toLocaleString()}
          </Typography>
        ) : '—',
    },
    {
      id: 'net_amount',
      label: 'Net Amount',
      align: 'right' as const,
      width: 130,
      render: (row: ProjectEstimate) =>
        row.net_amount ? (
          <Typography variant="body2" sx={{ fontWeight: 700, color: 'slate.900' }}>
            ₹{row.net_amount.toLocaleString()}
          </Typography>
        ) : '—',
    },
    {
      id: 'status',
      label: 'Governance Status',
      width: 150,
      render: (row: ProjectEstimate) => (
        <Stack direction="row" spacing={1} alignItems="center">
          <StatusChip status={row.status} label={row.status_display} />
          {row.is_locked && (
            <LockIcon sx={{ fontSize: 14, color: 'success.main' }} />
          )}
        </Stack>
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Project Estimates"
        subtitle="Repository of engineering estimates, BOQ datasets, and structural valuations"
        breadcrumbs={[{ label: 'Estimates' }, { label: 'Registry' }]}
        actions={
          <Stack direction="row" spacing={1.5}>
            <Button
              variant="outlined"
              size="small"
              startIcon={<ExportIcon />}
              sx={{ borderRadius: 2 }}
            >
              Export Registry
            </Button>
            <Button
              variant="contained"
              size="small"
              startIcon={<AddIcon />}
              onClick={() => navigate('/estimates/create')}
              sx={{ borderRadius: 2 }}
            >
              Create Estimate
            </Button>
          </Stack>
        }
      />

      <Paper variant="outlined" sx={{ mb: 3, p: 2, borderRadius: 3, display: 'flex', gap: 2, alignItems: 'center', backgroundColor: alpha('#f8fafc', 0.5) }}>
        <SearchIcon sx={{ color: 'text.disabled' }} fontSize="small" />
        <Typography variant="body2" color="text.secondary" sx={{ flexGrow: 1 }}>Filter by department, scheme, or estimate ID...</Typography>
        <Button size="small" startIcon={<FilterIcon />} variant="text">Advanced Filters</Button>
      </Paper>

      {isLoading ? (
        <LoadingState message="Fetching estimate registry..." />
      ) : (
        <Paper variant="outlined" sx={{ borderRadius: 4, overflow: 'hidden' }}>
          <DataTable
            columns={columns}
            data={estimates || []}
            keyExtractor={(row) => row.id}
            onRowClick={(row) => navigate(`/estimates/${row.id}`)}
          />
        </Paper>
      )}

      {!isLoading && estimates?.length === 0 && (
        <Box sx={{ p: 10, textAlign: 'center' }}>
          <Typography variant="h6" color="text.disabled" gutterBottom>No estimates found</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>Initialize your project pipeline by creating your first estimate.</Typography>
          <Button variant="contained" onClick={() => navigate('/estimates/create')}>Create Estimate</Button>
        </Box>
      )}
    </Box>
  );
};

export default EstimateListPage;

```

### File: `frontend/src/pages/estimates/EstimateWizardPage.tsx`

```tsx
import React, { useState, useMemo } from 'react';
import {
  Box,
  Stepper,
  Step,
  StepLabel,
  Button,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Typography,
  Card,
  CardContent,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Grid,
  Alert,
  Chip,
  Stack,
  CircularProgress,
  alpha,
  Divider,
} from '@mui/material';
import {
  Add as AddIcon,
  DeleteOutline as DeleteIcon,
  Search as SearchIcon,
  NavigateNext,
  NavigateBefore,
  CheckCircle as CheckIcon,
  CalculateOutlined as CalculateIcon,
  InfoOutlined as InfoIcon,
  HistoryOutlined as HistoryIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { estimateApi } from '../../services/estimateApi';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import type { SSRItem, SSRVersion } from '../../types/ssr';

interface BOQEntry {
  tempId: string;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  is_ssr_based: boolean;
  ssr_item_id: number | null;
  ssr_item_code: string | null;
}

const STEPS = ['Project Definition', 'Policy Context', 'BOQ Engineering', 'Final Audit'];

const EstimateWizardPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [activeStep, setActiveStep] = useState(0);

  // Step 1 state
  const [projectInfo, setProjectInfo] = useState({
    title: '',
    location: 'Mumbai, Maharashtra',
    department: 'Public Works Department',
    estimate_type: 'Original',
    funding_source: 'State Budget',
    scheme: 'District Infrastructure Plan',
  });

  // Step 2 state
  const [selectedVersionId, setSelectedVersionId] = useState<number | null>(null);

  // Step 3 state
  const [boqItems, setBoqItems] = useState<BOQEntry[]>([]);
  const [searchDialogOpen, setSearchDialogOpen] = useState(false);
  const [ssrSearchQuery, setSsrSearchQuery] = useState('');
  const [ssrSearchResults, setSsrSearchResults] = useState<SSRItem[]>([]);
  const [isSearching, setIsSearching] = useState(false);

  // Fetch SSR versions
  const { data: versions } = useQuery({
    queryKey: ['ssr-versions-active'],
    queryFn: () => ssrApi.getVersions({ status: 'active', limit: 50 }),
  });

  // Create estimate mutation
  const createMutation = useMutation({
    mutationFn: async () => {
      if (!selectedVersionId) throw new Error('Select an SSR version');

      const estimate = await estimateApi.createEstimate({
        ...projectInfo,
        ssr_version: selectedVersionId,
      });

      for (const item of boqItems) {
        await estimateApi.addBOQItem(estimate.id, {
          item_number: item.item_number,
          description: item.description,
          unit: item.unit,
          rate: item.rate,
          quantity: item.quantity,
          is_ssr_based: item.is_ssr_based,
          ssr_item: item.ssr_item_id || undefined,
        });
      }

      return estimate;
    },
    onSuccess: (data) => {
      queryClient.invalidateQueries({ queryKey: ['estimates'] });
      window.location.href = `/estimates/${data.id}`;
    },
  });

  // Financial summary
  const financialSummary = useMemo(() => {
    const baseAmount = boqItems.reduce((sum, item) => sum + item.total_amount, 0);
    const labourCess = baseAmount * 0.01;
    const gst = baseAmount * 0.18;
    const contingency = baseAmount * 0.03;
    const royalty = baseAmount * 0.05;
    const netAmount = baseAmount + labourCess + gst + contingency + royalty;
    return { baseAmount, labourCess, gst, contingency, royalty, netAmount };
  }, [boqItems]);

  const handleSSRSearch = async () => {
    if (!ssrSearchQuery.trim()) return;
    setIsSearching(true);
    try {
      const results = await ssrApi.searchItems(ssrSearchQuery);
      setSsrSearchResults(results);
    } catch {
      setSsrSearchResults([]);
    } finally {
      setIsSearching(false);
    }
  };

  const addSSRItemToBOQ = (ssrItem: SSRItem) => {
    const tempId = `temp-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`;
    const newItem: BOQEntry = {
      tempId,
      item_number: ssrItem.item_code,
      description: ssrItem.description,
      unit: ssrItem.unit,
      rate: Number(ssrItem.rate || 0),
      quantity: 1,
      total_amount: Number(ssrItem.rate || 0),
      is_ssr_based: true,
      ssr_item_id: ssrItem.id,
      ssr_item_code: ssrItem.item_code,
    };
    setBoqItems((prev) => [...prev, newItem]);
    setSearchDialogOpen(false);
  };

  const addManualItem = () => {
    const tempId = `temp-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`;
    const newItem: BOQEntry = {
      tempId,
      item_number: `${boqItems.length + 1}`,
      description: '',
      unit: 'Nos',
      rate: 0,
      quantity: 0,
      total_amount: 0,
      is_ssr_based: false,
      ssr_item_id: null,
      ssr_item_code: null,
    };
    setBoqItems((prev) => [...prev, newItem]);
  };

  const updateBOQItem = (tempId: string, field: string, value: string | number) => {
    setBoqItems((prev) =>
      prev.map((item) => {
        if (item.tempId !== tempId) return item;
        const updated = { ...item, [field]: value };
        if (field === 'rate' || field === 'quantity') {
          const rate = field === 'rate' ? Number(value) : updated.rate;
          const qty = field === 'quantity' ? Number(value) : updated.quantity;
          updated.total_amount = rate * qty;
        }
        return updated;
      })
    );
  };

  const removeBOQItem = (tempId: string) => {
    setBoqItems((prev) => prev.filter((item) => item.tempId !== tempId));
  };

  const isStepValid = (step: number): boolean => {
    switch (step) {
      case 0: return !!(projectInfo.title && projectInfo.department);
      case 1: return !!selectedVersionId;
      case 2: return boqItems.length > 0;
      case 3: return true;
      default: return false;
    }
  };

  return (
    <Box>
      <PageHeader
        title="Project Estimator"
        subtitle="Professional infrastructure estimate creation wizard with automated SSR integration"
        breadcrumbs={[{ label: 'Estimates', href: '/estimates' }, { label: 'Wizard' }]}
        actions={
           <Stack direction="row" spacing={1} alignItems="center">
             <HistoryIcon color="disabled" fontSize="small" />
             <Typography variant="caption" color="text.secondary">Autosaved just now</Typography>
           </Stack>
        }
      />

      <Box sx={{ mb: 6 }}>
        <Stepper activeStep={activeStep} alternativeLabel>
          {STEPS.map((label) => (
            <Step key={label}>
              <StepLabel sx={{ '& .MuiStepLabel-label': { fontWeight: 600, fontSize: '0.8125rem' } }}>{label}</StepLabel>
            </Step>
          ))}
        </Stepper>
      </Box>

      <Grid container spacing={4}>
        <Grid item xs={12} lg={8.5}>
          <Paper variant="outlined" sx={{ p: { xs: 3, md: 5 }, borderRadius: 4, minHeight: 500 }}>
            {/* Step 0: Definition */}
            {activeStep === 0 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 3 }}>Project Definition</Typography>
                <Grid container spacing={3}>
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Estimate Title"
                      placeholder="e.g. Reconstruction of Bridge at Village N"
                      value={projectInfo.title}
                      onChange={(e) => setProjectInfo(p => ({ ...p, title: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Work Location"
                      value={projectInfo.location}
                      onChange={(e) => setProjectInfo(p => ({ ...p, location: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Authorized Department"
                      value={projectInfo.department}
                      onChange={(e) => setProjectInfo(p => ({ ...p, department: e.target.value }))}
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <FormControl fullWidth>
                      <InputLabel>Estimate Category</InputLabel>
                      <Select
                        value={projectInfo.estimate_type}
                        label="Estimate Category"
                        onChange={(e) => setProjectInfo(p => ({ ...p, estimate_type: e.target.value }))}
                      >
                        <MenuItem value="Original">Original Estimate</MenuItem>
                        <MenuItem value="Revised">Revised Estimate</MenuItem>
                        <MenuItem value="Supplementary">Supplementary Estimate</MenuItem>
                      </Select>
                    </FormControl>
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Funding / Scheme"
                      value={projectInfo.scheme}
                      onChange={(e) => setProjectInfo(p => ({ ...p, scheme: e.target.value }))}
                    />
                  </Grid>
                </Grid>
              </Box>
            )}

            {/* Step 1: Policy */}
            {activeStep === 1 && (
              <Box>
                <Typography variant="h6" sx={{ fontWeight: 800, mb: 3 }}>Policy Context</Typography>
                <Alert severity="info" icon={<InfoIcon />} sx={{ mb: 4, borderRadius: 3 }}>
                  Select the Schedule of Rates (SSR) version that will govern this estimate. The system will automatically apply regional factors and unit rates from the selected context.
                </Alert>
                <Grid container spacing={3}>
                  {(versions || []).map((v: SSRVersion) => (
                    <Grid item xs={12} md={6} key={v.id}>
                      <Card 
                        variant="outlined" 
                        onClick={() => setSelectedVersionId(v.id)}
                        sx={{ 
                          cursor: 'pointer',
                          borderColor: selectedVersionId === v.id ? 'primary.main' : 'divider',
                          backgroundColor: selectedVersionId === v.id ? alpha('#2563eb', 0.05) : 'white',
                          transition: 'all 0.2s',
                          position: 'relative',
                          '&:hover': { borderColor: 'primary.main', backgroundColor: alpha('#2563eb', 0.02) }
                        }}
                      >
                        <CardContent sx={{ p: 3 }}>
                          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                            <Box>
                              <Typography variant="subtitle1" sx={{ fontWeight: 700 }}>{v.name}</Typography>
                              <Typography variant="caption" color="text.secondary">{v.version_number} • {v.schedule_type.toUpperCase()}</Typography>
                            </Box>
                            {selectedVersionId === v.id && <CheckIcon color="primary" />}
                          </Box>
                          <Divider sx={{ my: 1.5 }} />
                          <Typography variant="body2" color="text.secondary">Contains {v.total_items.toLocaleString()} registered line items.</Typography>
                        </CardContent>
                      </Card>
                    </Grid>
                  ))}
                </Grid>
              </Box>
            )}

            {/* Step 2: BOQ Engineering */}
            {activeStep === 2 && (
              <Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
                  <Typography variant="h6" sx={{ fontWeight: 800 }}>BOQ Engineering</Typography>
                  <Stack direction="row" spacing={1.5}>
                    <Button
                      variant="contained"
                      size="small"
                      startIcon={<SearchIcon />}
                      onClick={() => setSearchDialogOpen(true)}
                      sx={{ borderRadius: 2 }}
                    >
                      Import from SSR
                    </Button>
                    <Button
                      variant="outlined"
                      size="small"
                      startIcon={<AddIcon />}
                      onClick={addManualItem}
                      sx={{ borderRadius: 2 }}
                    >
                      Manual Line
                    </Button>
                  </Stack>
                </Box>

                <TableContainer sx={{ border: '1px solid #e2e8f0', borderRadius: 3, mb: 2 }}>
                  <Table size="small">
                    <TableHead>
                      <TableRow sx={{ backgroundColor: '#f8fafc' }}>
                        <TableCell sx={{ fontWeight: 700, width: 60 }}>Code</TableCell>
                        <TableCell sx={{ fontWeight: 700 }}>Description</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 80 }}>Unit</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 100 }} align="right">Rate (₹)</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 100 }} align="right">Quantity</TableCell>
                        <TableCell sx={{ fontWeight: 700, width: 120 }} align="right">Amount (₹)</TableCell>
                        <TableCell sx={{ width: 40 }} />
                      </TableRow>
                    </TableHead>
                    <TableBody>
                      {boqItems.map((item) => (
                        <TableRow key={item.tempId} hover>
                          <TableCell>
                            <Typography variant="caption" sx={{ fontWeight: 700, color: 'primary.main' }}>{item.item_number}</Typography>
                          </TableCell>
                          <TableCell>
                             <TextField
                              fullWidth
                              variant="standard"
                              multiline
                              value={item.description}
                              onChange={(e) => updateBOQItem(item.tempId, 'description', e.target.value)}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', lineHeight: 1.4 } }}
                            />
                          </TableCell>
                          <TableCell>
                             <TextField
                              variant="standard"
                              value={item.unit}
                              onChange={(e) => updateBOQItem(item.tempId, 'unit', e.target.value)}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem' } }}
                            />
                          </TableCell>
                          <TableCell align="right">
                             <TextField
                              type="number"
                              variant="standard"
                              value={item.rate}
                              onChange={(e) => updateBOQItem(item.tempId, 'rate', Number(e.target.value))}
                              InputProps={{ disableUnderline: true, style: { fontSize: '0.8125rem', textAlign: 'right', fontWeight: 600 } }}
                            />
                          </TableCell>
           

... TRUNCATED. Original file length: 29403 characters ...
```

### File: `frontend/src/pages/PlaceholderPage.tsx`

```tsx
import React from 'react';
import { Box, Typography, Card, CardContent } from '@mui/material';
import PageHeader from '../components/common/PageHeader';

const PlaceholderPage: React.FC<{ title: string }> = ({ title }) => (
  <Box>
    <PageHeader title={title} />
    <Card variant="outlined">
      <CardContent>
        <Typography variant="body2" color="text.secondary">
          The {title} module is currently under development. Please check back later.
        </Typography>
      </CardContent>
    </Card>
  </Box>
);

export default PlaceholderPage;

```

### File: `frontend/src/pages/ssr/SSRExplorerPage.tsx`

```tsx
import React, { useState, useMemo, useEffect, useCallback } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { Box, Typography, Button, Stack } from '@mui/material';
import { Add as AddIcon } from '@mui/icons-material';

import { ssrApi } from '../../services/ssrApi';
import WorkspaceShell from '../../components/layout/WorkspaceShell';
import ExplorerToolbar from '../../components/ssr/ExplorerToolbar';
import ExcelWorkspace from '../../components/ssr/ExcelWorkspace';
import PDFWorkspace from '../../components/ssr/PDFWorkspace';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import { SSRSourceFile, SSRSheet, ExplorerRowData, SSRMarkdownPage } from '../../types/ssr';

const SSRExplorerPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  
  // URL-driven state
  const rawSourceFileId = searchParams.get('sourceFile') || searchParams.get('fileId');
  const selectedFileId = rawSourceFileId ? Number(rawSourceFileId) : null;
  const selectedSheetIndex = searchParams.get('sheet') ? Number(searchParams.get('sheet')) : 0;
  const selectedPageId = searchParams.get('pageId') ? Number(searchParams.get('pageId')) : null;
  const targetPageNumber = searchParams.get('page') ? Number(searchParams.get('page')) : null;
  const viewMode = (searchParams.get('view') as 'split' | 'original' | 'markdown') || 'split';
  const density = (searchParams.get('density') as 'compact' | 'standard') || 'compact';

  const [searchQuery, setSearchQuery] = useState('');

  // Fetch Source Files
  const { data: sourceFiles = [], isLoading: filesLoading, refetch: refetchFiles } = useQuery({
    queryKey: ['ssr-source-files-explorer'],
    queryFn: () => ssrApi.getSourceFiles({ limit: 100 }),
  });

  const selectedFile = useMemo(() => 
    sourceFiles.find((f: SSRSourceFile) => f.id === selectedFileId),
    [sourceFiles, selectedFileId]
  );

  const isExcel = selectedFile?.file_type === 'excel';
  const isPdf = selectedFile?.file_type === 'pdf';

  // Excel: Fetch Sheets
  const { data: sheetData, isLoading: sheetsLoading } = useQuery({
    queryKey: ['ssr-sheets', selectedFileId],
    queryFn: () => (selectedFileId && isExcel ? ssrApi.getSheets(selectedFileId) : null),
    enabled: !!selectedFileId && isExcel,
  });

  const sheets = sheetData?.sheets || [];
  const currentSheet = sheets[selectedSheetIndex];

  // Excel: Fetch Row Data
  const { data: rowData, isLoading: rowsLoading } = useQuery({
    queryKey: ['ssr-sheet-data', currentSheet?.id],
    queryFn: () => (currentSheet ? ssrApi.getSheetData(currentSheet.id, { limit: 1000 }) : null),
    enabled: !!currentSheet && isExcel,
  });

  // PDF: Fetch Page List (Metadata)
  const { data: pdfPages = [], isLoading: pdfPagesLoading } = useQuery({
    queryKey: ['ssr-pdf-pages', selectedFileId],
    queryFn: () => (selectedFileId && isPdf ? ssrApi.getPdfPages(selectedFileId) : null),
    enabled: !!selectedFileId && isPdf,
  });

  // PDF: Fetch Single Page Data (Lazy Loading)
  const { data: singlePageResponse, isLoading: pageDataLoading } = useQuery({
    queryKey: ['ssr-page-data', selectedPageId],
    queryFn: () => (selectedPageId ? ssrApi.getPageData(selectedPageId) : null),
    enabled: !!selectedPageId && isPdf,
  });

  // UI Handlers
  const handleFileChange = (id: number) => {
    const file = sourceFiles.find(f => f.id === id);
    setSearchParams({ 
      fileId: id.toString(),
      view: viewMode,
      density
    });
  };

  const handleSheetChange = (index: number) => {
    setSearchParams(prev => {
      prev.set('sheet', index.toString());
      return prev;
    });
  };

  const handlePageSelect = (id: number) => {
    setSearchParams(prev => {
      prev.set('pageId', id.toString());
      return prev;
    });
  };

  const handleViewModeChange = (mode: 'split' | 'original' | 'markdown') => {
    setSearchParams(prev => {
      prev.set('view', mode);
      return prev;
    });
  };

  const handleDensityChange = (d: 'compact' | 'standard') => {
    setSearchParams(prev => {
      prev.set('density', d);
      return prev;
    });
  };

  // Initial selection if none
  useEffect(() => {
    if (!selectedFileId && sourceFiles.length > 0) {
      // Don't auto-select to avoid surprising user, but maybe show first?
    }
    
    if (isPdf && pdfPages && pdfPages.length > 0) {
      // If we have a target page number from URL, find its ID
      if (targetPageNumber && !selectedPageId) {
        const targetPage = pdfPages.find((p: any) => p.page_number === targetPageNumber);
        if (targetPage) {
          handlePageSelect(targetPage.id);
          return;
        }
      }

      // Default to first page if none selected
      if (!selectedPageId) {
        handlePageSelect(pdfPages[0].id);
      }
    }
  }, [sourceFiles, isPdf, pdfPages, selectedFileId, selectedPageId, targetPageNumber]);

  const navigate = useNavigate();

  const toolbar = (
    <ExplorerToolbar
      sourceFiles={sourceFiles.filter(f => f.upload_status === 'completed')}
      selectedFileId={selectedFileId}
      onFileChange={handleFileChange}
      onRefresh={refetchFiles}
      viewMode={viewMode}
      onViewModeChange={handleViewModeChange}
      density={density}
      onDensityChange={handleDensityChange}
      searchQuery={searchQuery}
      onSearchChange={setSearchQuery}
      onSearchSubmit={() => {}} // Search is handled by filtering in workspaces
      loading={filesLoading || sheetsLoading || pdfPagesLoading}
    />
  );

  return (
    <WorkspaceShell
      title="SSR Explorer"
      subtitle={
        selectedFile 
          ? `Analyzing: ${selectedFile.file_name} • ${selectedFile.metadata?.department || 'N/A'} • ${selectedFile.metadata?.version_number || 'N/A'} • ${selectedFile.metadata?.region || 'N/A'}` 
          : 'Intelligent Schedule of Rates Inspector'
      }
      toolbar={toolbar}
      actions={
        isPdf && selectedFileId && (
          <Stack direction="row" spacing={1}>
            <Button
              variant="contained"
              size="small"
              onClick={() =>
                navigate(`/ssr/file-datasets?sourceFile=${selectedFileId}`)
              }
            >
              Open File Dataset
            </Button>
            <Button
              variant="outlined"
              size="small"
              onClick={() =>
                navigate(`/ssr/extracted-tables?sourceFile=${selectedFileId}`)
              }
            >
              View Extracted Tables
            </Button>
          </Stack>
        )
      }
      fullWidth
    >
      {!selectedFileId ? (
        <Box sx={{ flexGrow: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', p: 4, textAlign: 'center' }}>
          <Typography variant="h5" color="text.secondary" gutterBottom>No Source File Selected</Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3, maxWidth: 400 }}>
            Select an ingested SSR file from the toolbar above to begin your engineering analysis.
          </Typography>
          <Button variant="contained" startIcon={<AddIcon />} href="/ssr/upload">Upload New SSR</Button>
        </Box>
      ) : isExcel ? (
        <ExcelWorkspace
          sheets={sheets}
          selectedSheetIndex={selectedSheetIndex}
          onSheetChange={handleSheetChange}
          rows={rowData?.rows || []}
          density={density}
          loading={rowsLoading}
        />
      ) : isPdf ? (
        <PDFWorkspace
          pages={pdfPages || []}
          selectedPageId={selectedPageId}
          selectedPageData={singlePageResponse?.page || null}
          onPageSelect={handlePageSelect}
          viewMode={viewMode}
          initialPage={targetPageNumber || undefined}
          initialView={viewMode}
          loading={pdfPagesLoading}
          pageLoading={pageDataLoading}
        />
      ) : (
        <Box sx={{ p: 4 }}><ErrorState message="Unsupported file type or invalid source file." /></Box>
      )}
    </WorkspaceShell>
  );
};

export default SSRExplorerPage;

```

### File: `frontend/src/pages/ssr/SSRExtractedTablesPage.tsx`

```tsx
import React, { useState, useEffect } from "react";
import {
  Box,
  Paper,
  Typography,
  Select,
  MenuItem,
  TextField,
  Button,
  Chip,
  Tabs,
  Tab,
  Table,
  TableHead,
  TableBody,
  TableRow,
  TableCell,
  Stack,
  Divider,
  List,
  ListItemButton,
  ListItemText,
  ListItemIcon,
  FormControl,
  InputLabel,
  Card,
  CardContent,
  Grid,
  Tooltip,
} from "@mui/material";
import { 
  TableChart as TableIcon, 
  Article as MarkdownIcon, 
  Code as JsonIcon,
  FilterList as FilterIcon,
  OpenInNew as OpenInNewIcon,
  Assignment as PageIcon,
  Troubleshoot as ConfidenceIcon,
  Build as BuildIcon
} from "@mui/icons-material";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useTheme, alpha } from "@mui/material/styles";
import { ssrApi } from "../../services/ssrApi";
import LoadingState from "../../components/common/LoadingState";
import ErrorState from "../../components/common/ErrorState";
import EmptyState from "../../components/common/EmptyState";
import WorkspaceShell from "../../components/layout/WorkspaceShell";
import { SSRSourceFile, SSRExtractedTable } from "../../types/ssr";

const SSRExtractedTablesPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const theme = useTheme();
  
  const sourceFileIdFromUrl = searchParams.get("sourceFile");
  
  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [loadingFiles, setLoadingFiles] = useState(true);
  const [tables, setTables] = useState<SSRExtractedTable[]>([]);
  const [loadingTables, setLoadingTables] = useState(false);
  const [selectedTableId, setSelectedTableId] = useState<number | null>(null);
  const [activeTab, setActiveTab] = useState(0);
  
  // Filters
  const [pageFilter, setPageFilter] = useState("");
  const [typeFilter, setTypeFilter] = useState("");
  const [error, setError] = useState<string | null>(null);

  const selectedSourceId = sourceFileIdFromUrl ? Number(sourceFileIdFromUrl) : null;
  const isValidSourceFileId = selectedSourceId !== null && Number.isFinite(selectedSourceId) && selectedSourceId > 0;

  const isPageColumn = (header: string) => {
    const h = header.toLowerCase();
    return h === 'page' || h === 'page no' || h === 'page number';
  };

  const isContentColumn = (header: string) => {
    const h = header.toLowerCase();
    return h === 'content' || h === 'description' || h === 'classification' || h === 'particular';
  };

  const parsePageNumber = (value: any): number | null => {
    if (!value) return null;
    const str = String(value);
    // Extract first number found. Matches "7", "1 - 6", "Page 12", "40 - 43"
    const match = str.match(/\d+/);
    return match ? parseInt(match[0]) : null;
  };

  useEffect(() => {
    loadSourceFiles();
  }, []);

  useEffect(() => {
    if (isValidSourceFileId) {
      loadExtractedTables(selectedSourceId!);
    } else {
      setTables([]);
      setSelectedTableId(null);
    }
  }, [selectedSourceId]);

  const loadSourceFiles = async () => {
    try {
      setLoadingFiles(true);
      const files = await ssrApi.getSourceFiles();
      // Filter for PDF or those likely to have extractions
      const pdfFiles = files.filter(f => f.file_type === 'pdf' || f.upload_status === 'completed');
      setSourceFiles(pdfFiles);
    } catch (error) {
      console.error("Failed to load source files", error);
    } finally {
      setLoadingFiles(false);
    }
  };

  const loadExtractedTables = async (sourceId: number) => {
    if (!sourceId || isNaN(sourceId)) return;
    
    try {
      setLoadingTables(true);
      setError(null);
      const response = await ssrApi.explorer.extractedTables(sourceId);
      if (response.success) {
        const data = response.data || [];
        setTables(data);
        if (data.length > 0 && !selectedTableId) {
          setSelectedTableId(data[0].id);
        }
      } else {
        setError(response.error || "Failed to load tables");
      }
    } catch (error: any) {
      console.error("Failed to load tables", error);
      setError(
        error?.response?.data?.error || 
        error?.response?.data?.detail || 
        "Failed to load extracted tables"
      );
    } finally {
      setLoadingTables(false);
    }
  };

  const handleSourceChange = (event: any) => {
    const id = Number(event.target.value);
    if (id) {
      setSearchParams({ sourceFile: String(id) });
    } else {
      setSearchParams({});
    }
    setSelectedTableId(null);
  };

  const selectedTable = tables.find(t => t.id === selectedTableId);
  
  const filteredTables = tables.filter(t => {
    const matchesPage = pageFilter ? t.page_number.toString() === pageFilter : true;
    const matchesType = typeFilter ? t.detected_table_type === typeFilter : true;
    return matchesPage && matchesType;
  });

  const stats = {
    totalTables: tables.length,
    totalRows: tables.reduce((sum, t) => sum + t.row_count, 0),
    pagesCovered: new Set(tables.map(t => t.page_number)).size
  };

  const renderTableContent = () => {
    if (!selectedTable) return <EmptyState title="Select a table to view" />;

    if (activeTab === 0) {
      const headers = selectedTable.headers || [];
      const rows = selectedTable.rows || [];

      if (!headers.length || !rows.length) {
        return <EmptyState title="No structured rows found" />;
      }

      const pageCol = headers.find(isPageColumn);

      return (
        <Box sx={{ overflow: "auto", height: "100%" }}>
          <Table size="small" stickyHeader>
            <TableHead>
              <TableRow>
                {headers.map((header) => (
                  <TableCell key={header} sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>
                    {header}
                  </TableCell>
                ))}
                <TableCell sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>Actions</TableCell>
              </TableRow>
            </TableHead>
            <TableBody>
              {rows.map((row, rowIndex) => {
                const targetPage = pageCol ? parsePageNumber(row[pageCol]) : null;
                const isClickable = !!targetPage;

                const handleRowClick = () => {
                  if (targetPage) {
                    navigate(`/ssr/explorer?sourceFile=${selectedSourceId}&page=${targetPage}&view=split`);
                  }
                };

                return (
                  <Tooltip 
                    key={rowIndex} 
                    title={isClickable ? "Open this section in PDF Explorer" : ""}
                    placement="top-start"
                    enterDelay={500}
                  >
                    <TableRow 
                      hover 
                      onClick={handleRowClick}
                      sx={{ 
                        cursor: isClickable ? 'pointer' : 'default',
                        '&:hover': isClickable ? { backgroundColor: alpha(theme.palette.primary.main, 0.05) } : {}
                      }}
                    >
                      {headers.map((header) => {
                        const isContent = isContentColumn(header);
                        const value = row[header] ?? "";
                        return (
                          <TableCell 
                            key={header}
                            sx={{
                              color: isContent && isClickable ? 'primary.main' : 'inherit',
                              fontWeight: isContent && isClickable ? 600 : 'inherit',
                              textDecoration: isContent && isClickable ? 'underline' : 'none',
                              textDecorationStyle: 'dotted'
                            }}
                          >
                            {value}
                          </TableCell>
                        );
                      })}
                      <TableCell>
                        {targetPage && (
                          <Button 
                            size="small" 
                            variant="text" 
                            onClick={(e) => {
                              e.stopPropagation();
                              handleRowClick();
                            }}
                            sx={{ minWidth: 0, p: 0.5 }}
                          >
                            Open P.{targetPage}
                          </Button>
                        )}
                      </TableCell>
                    </TableRow>
                  </Tooltip>
                );
              })}
            </TableBody>
          </Table>
        </Box>
      );
    }

    if (activeTab === 1) {
      return (
        <Box sx={{ p: 2, backgroundColor: '#f8fafc', borderRadius: 1, height: '100%', overflow: 'auto' }}>
          <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
            {selectedTable.raw_markdown}
          </pre>
        </Box>
      );
    }

    return (
      <Box sx={{ p: 2, backgroundColor: '#1e293b', color: '#e2e8f0', borderRadius: 1, height: '100%', overflow: 'auto' }}>
        <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
          {JSON.stringify(selectedTable.rows, null, 2)}
        </pre>
      </Box>
    );
  };

  if (loadingFiles) return <LoadingState message="Loading source files..." />;

  return (
    <WorkspaceShell
      title="Extracted Markdown Tables"
      subtitle={sourceFiles.find(f => f.id === selectedSourceId)?.file_name || "Select a source file to view extraction results"}
      actions={
        <Stack direction="row" spacing={2} alignItems="center">
          <FormControl size="small" sx={{ minWidth: 200 }}>
            <InputLabel>Source File</InputLabel>
            <Select
              value={selectedSourceId || ""}
              label="Source File"
              onChange={handleSourceChange}
            >
              {sourceFiles.map(file => (
                <MenuItem key={file.id} value={file.id}>
                  {file.file_name}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
          {selectedSourceId && (
            <>
              <Button
                variant="contained"
                size="small"
                startIcon={<BuildIcon />}
                onClick={() => navigate(`/ssr/file-datasets?sourceFile=${selectedSourceId}`)}
              >
                Build File Dataset
              </Button>
              <Button
                variant="outlined"
                size="small"
                startIcon={<OpenInNewIcon />}
                onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}`)}
              >
                Open in Explorer
              </Button>
            </>
          )}
        </Stack>
      }
    >
      {!isValidSourceFileId ? (
        <EmptyState 
          title="No Source File Selected" 
          description="Please select a PDF source file from the dropdown to view its extracted markdown tables."
        />
      ) : loadingTables ? (
        <LoadingState message="Fetching extracted tables..." />
      ) : error ? (
        <Box sx={{ p: 4 }}>
          <ErrorState message={error} onRetry={() => loadExtractedTables(selectedSourceId!)} />
        </Box>
      ) : tables.length === 0 ? (
        <EmptyState 
          title="No Tables Found" 
          description="No tables were automatically extracted from this document. This usually happens if the document doesn't contain standard tabular structures or the ingestion process is still running."
        />
      ) : (
        <Box sx={{ display: 'flex', height: '100%', overflow: 'hidden' }}>
          {/* Sidebar: Table List & Filters */}
          <Box sx={{ width: 320, borderRight: '1px solid', borderColor: 'divider', display: 'flex', flexDirection: 'column' }}>
            <Box sx={{ p: 2 }}>
              <Typography variant="overline" sx={{ fontWeight: 700, color: 'text.secondary' }}>
                Quick Stats
              </Typography>
              <Grid container spacing={1} sx={{ mt: 0.5, mb: 2 }}>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.totalTables}</Typography>
                    <Typography variant="caption">Tables</Typography>
                  </Card>
                </Grid>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.totalRows}</Typography>
                    <Typography variant="caption">Rows</Typography>
                  </Card>
                </Grid>
                <Grid item xs={4}>
                  <Card variant="outlined" sx={{ textAlign: 'center', py: 1 }}>
                    <Typography variant="h6">{stats.pagesCovered}</Typography>
                    <Typography variant="caption">Pages</Typography>
                  </Card>
                </Grid>
              </Grid>

              <Divider sx={{ my: 2 }} />

              <Stack spacing={2}>
                <TextField
                  label="Filter by Page"
                  size="small"
                  fullWidth
                  value={pageFilter}
                  onChange={(e) => setPageFilter(e.target.value)}
                  InputProps={{ startAdornment: <PageIcon sx={{ mr: 1, color: 'action.active', fontSize: 18 }} /> }}
                />
                <FormControl size="small" fullWidth>
                  <InputLabel>Table Type</InputLabel>
                  <Select
                    value={typeFilter}
                    label="Table Type"
                    onChange={(e) => setTypeFilter(e.target.value)}
                  >
                    <MenuItem value="">All Types</MenuItem>
                    <MenuItem value="ssr_items">SSR Items</MenuItem>
                    <MenuItem value="material_rates">Material Rates</MenuItem>
                    <MenuItem value="labour_rates">Labour Rates</MenuItem>
                    <MenuItem value="machinery_rates">Machinery Rates</MenuItem>
                    <MenuItem value="unknown">Unknown</MenuItem>
                  </Select>
                </FormControl>
              </Stack>
            </Box>

            <Divider />

            <List sx={{ flexGrow: 1, overflow: 'auto', p: 0 }}>
              {filteredTables.map((table) => (
                <ListItemButton
                  key={table.id}
                  selected={selectedTableId === table.id}
                  onClick={() => setSelectedTableId(table.id)}
                  sx={{
                    borderLeft: selectedTableId === table.id ? '4px solid' : '4px solid transparent',
                    borderLeftColor: 'primary.main',
                  }}
                >
                  <ListItemIcon sx={{ minWidth: 40 }}>
                    <TableIcon color={selectedTableId === table.id ? "primary" : "action"} fontSize="small" />
                  </ListItemIcon>
                  <ListItemText
                    primary={`Table ${table.table_index} (Page ${table.page_number})`}
                    secondary={
                      <Stack direction="row" spacing={1} sx={{ mt: 0.5 }}>
                        <Chip label={`${table.row_count} rows`} size="small" variant="outlined" sx={{ height: 18, fontSize: '10px' }} />
                        {table.detected_table_type && (
                          <Chip 
                            label={table.detected_table_type.replace('_', ' ')} 
                            size="small" 
                            color={table.detected_table_type === 'ssr_items' ? "success" : "default"}
                            variant="filled"
                            sx={{ height: 18, fontSize: '10px' }} 
                          />


... TRUNCATED. Original file length: 19093 characters ...
```

### File: `frontend/src/pages/ssr/SSRFileDatasetPage.tsx`

```tsx
import React, { useState, useEffect } from "react";
import {
  Box,
  Paper,
  Typography,
  Select,
  MenuItem,
  TextField,
  Button,
  Chip,
  Tabs,
  Tab,
  Table,
  TableHead,
  TableBody,
  TableRow,
  TableCell,
  Stack,
  Divider,
  List,
  ListItemButton,
  ListItemText,
  ListItemIcon,
  FormControl,
  InputLabel,
  Card,
  CardContent,
  Grid,
  Tooltip,
  TablePagination,
} from "@mui/material";
import {
  Storage as DatasetIcon,
  ViewModule as GroupIcon,
  ListAlt as RowsIcon,
  Code as JsonIcon,
  Schema as SchemaIcon,
  Build as BuildIcon,
  OpenInNew as OpenInNewIcon,
  Search as SearchIcon,
  FilterList as FilterIcon,
  CheckCircle as SuccessIcon,
  Error as ErrorIcon,
  Sync as ProcessingIcon,
} from "@mui/icons-material";
import { useSearchParams, useNavigate } from "react-router-dom";
import { useTheme, alpha } from "@mui/material/styles";
import { ssrApi } from "../../services/ssrApi";
import LoadingState from "../../components/common/LoadingState";
import ErrorState from "../../components/common/ErrorState";
import EmptyState from "../../components/common/EmptyState";
import WorkspaceShell from "../../components/layout/WorkspaceShell";
import { 
  SSRSourceFile, 
  SSRFileDataset, 
  SSRTableGroup, 
  SSRNormalizedTableRow 
} from "../../types/ssr";

const SSRFileDatasetPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();
  const theme = useTheme();

  const sourceFileIdFromUrl = searchParams.get("sourceFile");
  const datasetIdFromUrl = searchParams.get("datasetId");

  const [sourceFiles, setSourceFiles] = useState<SSRSourceFile[]>([]);
  const [loadingFiles, setLoadingFiles] = useState(true);
  
  const [dataset, setDataset] = useState<SSRFileDataset | null>(null);
  const [loadingDataset, setLoadingDataset] = useState(false);
  
  const [groups, setGroups] = useState<SSRTableGroup[]>([]);
  const [selectedGroupId, setSelectedGroupId] = useState<number | null>(null);
  
  const [rows, setRows] = useState<SSRNormalizedTableRow[]>([]);
  const [totalRows, setTotalRows] = useState(0);
  const [loadingRows, setLoadingRows] = useState(false);
  
  const [activeTab, setActiveTab] = useState(0);
  const [searchQuery, setSearchQuery] = useState("");
  const [page, setPage] = useState(0);
  const [rowsPerPage, setRowsPerPage] = useState(50);
  
  const [isBuilding, setIsBuilding] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const selectedSourceId = sourceFileIdFromUrl ? Number(sourceFileIdFromUrl) : null;

  useEffect(() => {
    loadSourceFiles();
  }, []);

  useEffect(() => {
    if (selectedSourceId) {
      loadDatasetBySource(selectedSourceId);
    } else if (datasetIdFromUrl) {
      loadDataset(Number(datasetIdFromUrl));
    }
  }, [selectedSourceId, datasetIdFromUrl]);

  useEffect(() => {
    if (dataset) {
      loadGroups(dataset.id);
    }
  }, [dataset]);

  useEffect(() => {
    if (selectedGroupId) {
      loadRows(selectedGroupId, page, rowsPerPage, searchQuery);
    }
  }, [selectedGroupId, page, rowsPerPage, searchQuery]);

  // Status Polling for Background Builds
  useEffect(() => {
    if (!dataset || dataset.status !== 'processing') return;

    const interval = window.setInterval(() => {
      // Reload summary to check status
      if (selectedSourceId) {
        loadDatasetBySource(selectedSourceId);
      } else if (dataset.id) {
        loadDataset(dataset.id);
      }
    }, 5000);

    return () => window.clearInterval(interval);
  }, [dataset?.id, dataset?.status, selectedSourceId]);

  const loadSourceFiles = async () => {
    try {
      setLoadingFiles(true);
      const files = await ssrApi.getSourceFiles();
      setSourceFiles(files);
    } catch (err) {
      console.error("Failed to load source files", err);
    } finally {
      setLoadingFiles(false);
    }
  };

  const loadDatasetBySource = async (sourceId: number) => {
    try {
      setLoadingDataset(true);
      setError(null);
      const ds = await ssrApi.dataset.getBySourceFile(sourceId);
      setDataset(ds);
    } catch (err: any) {
      console.error("Failed to load dataset", err);
      setError(err?.response?.data?.error || "Failed to load dataset summary");
    } finally {
      setLoadingDataset(false);
    }
  };

  const loadDataset = async (id: number) => {
    try {
      setLoadingDataset(true);
      setError(null);
      const ds = await ssrApi.dataset.get(id);
      setDataset(ds);
    } catch (err: any) {
      console.error("Failed to load dataset", err);
      setError(err?.response?.data?.error || "Failed to load dataset detail");
    } finally {
      setLoadingDataset(false);
    }
  };

  const loadGroups = async (id: number) => {
    try {
      const gList = await ssrApi.dataset.getGroups(id);
      setGroups(gList);
      if (gList.length > 0 && !selectedGroupId) {
        setSelectedGroupId(gList[0].id);
      }
    } catch (err) {
      console.error("Failed to load groups", err);
    }
  };

  const loadRows = async (groupId: number, p: number, rpp: number, q: string) => {
    try {
      setLoadingRows(true);
      const response = await ssrApi.dataset.getGroupRows(groupId, {
        limit: rpp,
        offset: p * rpp,
        search: q,
      });
      setRows(response.rows);
      setTotalRows(response.count);
    } catch (err) {
      console.error("Failed to load rows", err);
    } finally {
      setLoadingRows(false);
    }
  };

  const handleBuildDataset = async () => {
    if (!selectedSourceId) return;
    try {
      setIsBuilding(true);
      setError(null);
      // Backend build is now async (returns 202 Accepted)
      const response = await ssrApi.dataset.build(selectedSourceId);
      
      // Update local state with the initial processing dataset
      if (response && response.dataset) {
        setDataset(response.dataset);
      } else if (response) {
        // Fallback for older API versions or direct returns
        setDataset(response);
      }
      
      // Start polling happens automatically due to useEffect on dataset.status
    } catch (err: any) {
      console.error("Build failed", err);
      setError(err?.response?.data?.error || "Failed to start file dataset build. Ensure tables are extracted first.");
    } finally {
      setIsBuilding(false);
    }
  };

  const handleStopBuild = async () => {
    if (!dataset) return;
    try {
      setIsBuilding(true);
      await ssrApi.dataset.stop(dataset.id);
      await loadDataset(dataset.id);
    } catch (err: any) {
      console.error("Stop build failed", err);
    } finally {
      setIsBuilding(false);
    }
  };

  const handleSourceChange = (event: any) => {
    const id = event.target.value;
    setSearchParams({ sourceFile: String(id) });
    setDataset(null);
    setGroups([]);
    setRows([]);
    setSelectedGroupId(null);
    setPage(0);
  };

  const selectedGroup = groups.find(g => g.id === selectedGroupId);

  const renderStatusChip = (status: string) => {
    switch (status) {
      case 'ready':
        return <Chip icon={<SuccessIcon />} label="Ready" color="success" size="small" />;
      case 'processing':
        return <Chip icon={<ProcessingIcon sx={{ animation: 'spin 2s linear infinite' }} />} label="Processing" color="primary" size="small" />;
      case 'failed':
        return <Chip icon={<ErrorIcon />} label="Failed" color="error" size="small" />;
      default:
        return <Chip label={status} size="small" />;
    }
  };

  const renderContent = () => {
    if (!selectedGroup) return <EmptyState title="Select a table group" />;

    if (activeTab === 0) {
      const getColumnsForGroup = (group: SSRTableGroup) => {
        return group.canonical_headers.map(key => ({
          key,
          label: key.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())
        }));
      };

      const columns = getColumnsForGroup(selectedGroup);

      return (
        <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
          <Box sx={{ p: 2, borderBottom: '1px solid', borderColor: 'divider' }}>
            <TextField
              size="small"
              placeholder="Search in this group..."
              value={searchQuery}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setPage(0);
              }}
              InputProps={{ startAdornment: <SearchIcon sx={{ mr: 1, color: 'text.secondary' }} /> }}
              fullWidth
            />
          </Box>
          <Box sx={{ flexGrow: 1, overflow: 'auto' }}>
            {loadingRows ? (
              <LoadingState message="Loading rows..." />
            ) : rows.length === 0 ? (
              <EmptyState title="No rows found" />
            ) : (
              <Table size="small" stickyHeader>
                <TableHead>
                  <TableRow>
                    {columns.map(col => (
                      <TableCell key={col.key} sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>
                        {col.label}
                      </TableCell>
                    ))}
                    <TableCell sx={{ fontWeight: 700, backgroundColor: 'background.paper' }}>Source</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {rows.map((row) => (
                    <TableRow key={row.id} hover>
                      {columns.map(col => (
                        <TableCell key={col.key}>
                          {col.key === 'rate' ? (row.rate?.toLocaleString() || '-') : (row.row_data[col.key] || '-')}
                        </TableCell>
                      ))}
                      <TableCell>
                        <Tooltip title="View Source Page">
                          <Button
                            size="small"
                            variant="text"
                            onClick={() => navigate(`/ssr/explorer?sourceFile=${selectedSourceId}&page=${row.page_number}&view=split`)}
                            sx={{ minWidth: 0, py: 0 }}
                          >
                            P.{row.page_number}
                          </Button>
                        </Tooltip>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            )}
          </Box>
          <TablePagination
            component="div"
            count={totalRows}
            page={page}
            onPageChange={(_, p) => setPage(p)}
            rowsPerPage={rowsPerPage}
            onRowsPerPageChange={(e) => {
              setRowsPerPage(parseInt(e.target.value, 10));
              setPage(0);
            }}
          />
        </Box>
      );
    }

    if (activeTab === 1) {
      return (
        <Box sx={{ p: 2, backgroundColor: '#1e293b', color: '#e2e8f0', height: '100%', overflow: 'auto' }}>
          <pre style={{ margin: 0, fontFamily: 'JetBrains Mono, monospace', fontSize: '12px' }}>
            {JSON.stringify(rows.map(r => r.raw_row_data), null, 2)}
          </pre>
        </Box>
      );
    }

    if (activeTab === 2) {
      return (
        <Box sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>Canonical Schema</Typography>
          <Divider sx={{ mb: 2 }} />
          <Grid container spacing={2}>
            {selectedGroup.canonical_headers.map(h => (
              <Grid item xs={12} sm={6} md={4} key={h}>
                <Card variant="outlined">
                  <CardContent sx={{ py: 1.5, '&:last-child': { pb: 1.5 } }}>
                    <Typography variant="subtitle2" color="primary">{h}</Typography>
                    <Typography variant="caption" color="text.secondary">
                      Aliases: {Object.keys(selectedGroup.header_aliases).filter(k => selectedGroup.header_aliases[k] === h).join(', ') || 'None'}
                    </Typography>
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Box>
      );
    }

    return (
      <Box sx={{ p: 3 }}>
        <Typography variant="h6" gutterBottom>Group Metadata</Typography>
        <Divider sx={{ mb: 2 }} />
        <Stack spacing={2}>
          <Box>
            <Typography variant="overline">AI Reasoning</Typography>
            <Paper variant="outlined" sx={{ p: 2, bgcolor: alpha(theme.palette.info.main, 0.05) }}>
              <Typography variant="body2">{selectedGroup.ai_reasoning || "Rule-based classification"}</Typography>
            </Paper>
          </Box>
          <Box>
            <Typography variant="overline">Confidence</Typography>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <Typography variant="h4">{(selectedGroup.confidence * 100).toFixed(1)}%</Typography>
              {selectedGroup.confidence > 0.8 ? <SuccessIcon color="success" /> : <ErrorIcon color="warning" />}
            </Box>
          </Box>
        </Stack>
      </Box>
    );
  };

  return (
    <WorkspaceShell
      title="SSR File Dataset Builder"
      subtitle={dataset ? dataset.name : "Transform extracted tables into structured logical datasets"}
      actions={
        <Stack direction="row" spacing={2} alignItems="center">
          <FormControl size="small" sx={{ minWidth: 200 }}>
            <InputLabel>Source File</InputLabel>
            <Select
              value={selectedSourceId || ""}
              label="Source File"
              onChange={handleSourceChange}
            >
              {sourceFiles.map(file => (
                <MenuItem key={file.id} value={file.id}>
                  {file.file_name}
                </MenuItem>
              ))}
            </Select>
          </FormControl>
          
          {selectedSourceId && (
            <Stack direction="row" spacing={1}>
              {dataset?.status === "processing" && (
                <Button
                  variant="outlined"
                  color="error"
                  size="small"
                  onClick={handleStopBuild}
                  disabled={isBuilding}
                >
                  Stop Build
                </Button>
              )}
              <Button
                variant="contained"
                size="small"
                startIcon={dataset?.status === "processing" ? <ProcessingIcon sx={{ animation: 'spin 2s linear infinite' }} /> : <BuildIcon />}
                onClick={handleBuildDataset}
                disabled={isBuilding || dataset?.status === "processing"}
                sx={{ fontWeight: 700 }}
              >
                {dataset?.status === "processing" ? "Building..." : dataset ? "Rebuild Dataset" : "Build Dataset"}
              </Button>
            </Stack>
          )}
        </Stack>
      }
    >
      {!selectedSourceId ? (
        <EmptyState
          title="Select a source file"
          description="Choose an uploaded SSR file to build or view its structured dataset."
        />
      ) : loadingDataset ? (
        <LoadingState message="Checking for existing dataset..." />
      ) : error ? (
        <Box sx={{ p: 4 }}>
          <ErrorState message={error} />
          <Box sx={{ mt: 2, textAlign: 'center' }}>
            <Button variant="contained" onClick={handleBuildDataset}>Try Build Dataset Now</Button>
          </Box>
        </Box>
      ) : !dataset ? (
        <EmptyState
          title="No Dataset Found"
          description="This file has not been processed into a structured dataset yet. Click 'Build Dataset' to start."
          actionLabel="Build Dataset"
          onAction={handleBuildDataset}
        />
      ) : dataset.status === "processing" ? (
        <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', p: 4, textAlign: 'center' }}>
          <ProcessingIcon sx={{ fontSize: 64, color: 'primary.main', mb:

... TRUNCATED. Original file length: 22166 characters ...
```

### File: `frontend/src/pages/ssr/SSRReviewPage.tsx`

```tsx
import React, { useState, useCallback } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Checkbox,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Stack,
  Alert,
  Chip,
  LinearProgress,
} from '@mui/material';
import { CheckCircle, Cancel } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import LoadingState from '../../components/common/LoadingState';
import type { SSRItemStaging, SSRVersion, PromotionResult } from '../../types/ssr';

const SSRReviewPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selected, setSelected] = useState<Set<number>>(new Set());
  const [versionId, setVersionId] = useState<number | null>(null);
  const [confirmPromote, setConfirmPromote] = useState(false);
  const [promoteResult, setPromoteResult] = useState<PromotionResult | null>(null);

  const { data: versions } = useQuery({
    queryKey: ['ssr-versions-for-review'],
    queryFn: () => ssrApi.getVersions({ status: 'draft', limit: 50 }),
  });

  const { data: stagingItems, isLoading } = useQuery({
    queryKey: ['ssr-staging-items'],
    queryFn: () => ssrApi.getReviewQueue({ min_confidence: 0.0 }),
  });

  const reviewMutation = useMutation({
    mutationFn: ({ ids, action }: { ids: number[]; action: 'review' | 'reject' }) =>
      ssrApi.bulkReview(ids, action),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ssr-staging-items'] });
      setSelected(new Set());
    },
  });

  const promoteMutation = useMutation({
    mutationFn: () => {
      if (!versionId) throw new Error('Select a target version');
      return ssrApi.bulkPromote(Array.from(selected), versionId);
    },
    onSuccess: (data) => {
      setPromoteResult(data as PromotionResult);
      setConfirmPromote(false);
      queryClient.invalidateQueries({ queryKey: ['ssr-staging-items'] });
      setSelected(new Set());
    },
  });

  const toggleSelect = (id: number) => {
    setSelected((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  };

  const toggleAll = useCallback(() => {
    if (!stagingItems) return;
    if (selected.size === stagingItems.length) {
      setSelected(new Set());
    } else {
      setSelected(new Set(stagingItems.map((i: SSRItemStaging) => i.id)));
    }
  }, [stagingItems, selected.size]);

  const columns = [
    {
      id: 'select',
      label: (
        <Checkbox
          size="small"
          checked={stagingItems ? selected.size === stagingItems.length && stagingItems.length > 0 : false}
          indeterminate={selected.size > 0 && selected.size < (stagingItems?.length || 0)}
          onChange={toggleAll}
        />
      ),
      width: 50,
      render: (row: SSRItemStaging) => (
        <Checkbox
          size="small"
          checked={selected.has(row.id)}
          onChange={() => toggleSelect(row.id)}
        />
      ),
    },
    { id: 'item_code', label: 'Item Code', width: 120 },
    { id: 'description', label: 'Description', minWidth: 250 },
    { id: 'unit', label: 'Unit', width: 60 },
    {
      id: 'rate',
      label: 'Rate',
      align: 'right' as const,
      width: 100,
      render: (row: SSRItemStaging) => (row.rate != null ? `₹${row.rate.toLocaleString()}` : '—'),
    },
    { id: 'category', label: 'Category', width: 120 },
    { id: 'chapter', label: 'Chapter', width: 120 },
    {
      id: 'confidence',
      label: 'Confidence',
      width: 100,
      render: (row: SSRItemStaging) => (
        <LinearProgress
          variant="determinate"
          value={row.confidence * 100}
          color={row.confidence >= 0.8 ? 'success' : row.confidence >= 0.5 ? 'warning' : 'error'}
          sx={{ height: 8, borderRadius: 4 }}
        />
      ),
    },
    {
      id: 'review_status',
      label: 'Status',
      width: 100,
      render: (row: SSRItemStaging) => <StatusChip status={row.review_status} />,
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Review & Promote"
        subtitle="Review staging items and promote to SSR versions"
        breadcrumbs={[{ label: 'SSR Center' }, { label: 'Review & Promote' }]}
        actions={
          <Stack direction="row" spacing={1}>
            <Button
              variant="outlined"
              size="small"
              startIcon={<CheckCircle />}
              disabled={selected.size === 0}
              onClick={() => reviewMutation.mutate({ ids: Array.from(selected), action: 'review' })}
            >
              Mark Reviewed ({selected.size})
            </Button>
            <Button
              variant="outlined"
              size="small"
              color="error"
              startIcon={<Cancel />}
              disabled={selected.size === 0}
              onClick={() => reviewMutation.mutate({ ids: Array.from(selected), action: 'reject' })}
            >
              Reject ({selected.size})
            </Button>
            <Button
              variant="contained"
              size="small"
              disabled={selected.size === 0 || !versionId}
              onClick={() => setConfirmPromote(true)}
            >
              Promote to Version
            </Button>
          </Stack>
        }
      />

      <Card variant="outlined" sx={{ mb: 2, p: 1.5, display: 'flex', gap: 2, alignItems: 'center' }}>
        <FormControl size="small" sx={{ minWidth: 200 }}>
          <InputLabel>Target Version</InputLabel>
          <Select
            value={versionId ?? ''}
            label="Target Version"
            onChange={(e) => setVersionId(Number(e.target.value))}
          >
            {(versions || []).map((v: SSRVersion) => (
              <MenuItem key={v.id} value={v.id}>
                {v.name} ({v.version_number})
              </MenuItem>
            ))}
          </Select>
        </FormControl>

        <Typography variant="caption" color="text.secondary">
          {stagingItems?.length ?? 0} items in review queue • {selected.size} selected
        </Typography>
      </Card>

      {promoteResult && (
        <Alert
          severity="success"
          sx={{ mb: 2 }}
          onClose={() => setPromoteResult(null)}
        >
          Promotion complete. 
          <Box sx={{ mt: 1 }}>
            <Typography variant="caption">
              Promoted: {promoteResult.promoted} •{' '}
              Skipped Duplicates: {promoteResult.skipped_duplicates?.length ?? 0} •{' '}
              Conflicts: {promoteResult.conflict_items?.length ?? 0}
            </Typography>
          </Box>
        </Alert>
      )}

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={stagingItems || []}
          keyExtractor={(row) => row.id}
        />
      )}

      <ConfirmDialog
        open={confirmPromote}
        title="Confirm Promotion"
        message={`Are you sure you want to promote ${selected.size} items to the selected version? This will make them available for estimates.`}
        confirmLabel="Promote"
        onConfirm={() => promoteMutation.mutate()}
        onCancel={() => setConfirmPromote(false)}
      />
    </Box>
  );
};

export default SSRReviewPage;

```

### File: `frontend/src/pages/ssr/SSRUploadPage.tsx`

```tsx
import React, { useState, useEffect } from 'react';
import { 
  Box, 
  Grid, 
  Card, 
  CardContent, 
  Typography, 
  Button, 
  Stack, 
  TextField, 
  MenuItem,
  LinearProgress,
  IconButton,
  Tooltip,
  Divider,
  alpha,
  useTheme,
  Collapse,
  Paper,
  FormControl,
  InputLabel,
  Select
} from '@mui/material';
import { 
  CloudUpload as UploadIcon, 
  Description as FileIcon,
  CheckCircle as SuccessIcon,
  Error as ErrorIcon,
  History as HistoryIcon,
  PlayArrow as ProcessIcon,
  DeleteOutline as DeleteIcon,
  ExpandMore as ExpandMoreIcon,
  ExpandLess as ExpandLessIcon,
  Terminal as TerminalIcon,
  BarChart as MetricsIcon,
  CheckCircleOutline as ValidIcon,
  ErrorOutline as InvalidIcon,
  InfoOutlined as InfoIcon
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import toast from 'react-hot-toast';

import { ssrApi } from '../../services/ssrApi';
import WorkspaceShell from '../../components/layout/WorkspaceShell';
import StatusChip from '../../components/common/StatusChip';
import { SSRSourceFile, SSRIngestionTask, SSRScheduleType } from '../../types/ssr';

const SCHEDULE_TYPES: { label: string; value: SSRScheduleType }[] = [
  { label: 'SSR (Schedule of Rates)', value: 'ssr' },
  { label: 'CSR (Common Schedule of Rates)', value: 'csr' },
  { label: 'MJP Schedule', value: 'mjp' },
  { label: 'Departmental Rates', value: 'departmental' },
  { label: 'Custom Schedule', value: 'custom' },
];

const SSRUploadPage: React.FC = () => {
  const theme = useTheme();
  const queryClient = useQueryClient();
  
  // Form State
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [formData, setFormData] = useState({
    name: '',
    schedule_type: 'ssr' as SSRScheduleType,
    department: 'PWD',
    version_number: '',
    effective_from: '',
    region: 'Maharashtra',
  });

  const [uploading, setUploading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [expandedTask, setExpandedTask] = useState<number | null>(null);

  // Fetch ingestion tasks for monitoring
  const { data: tasks = [], isLoading: tasksLoading } = useQuery({
    queryKey: ['ssr-ingestion-tasks'],
    queryFn: () => ssrApi.getIngestionTasks({ limit: 50 }),
    refetchInterval: (query) => {
      const anyProcessing = query.state.data?.some(t => t.status === 'processing' || t.status === 'pending');
      return anyProcessing ? 3000 : false;
    }
  });

  const stats = {
    totalItems: tasks.reduce((acc, t) => acc + (t.total_items || 0), 0),
    validItems: tasks.reduce((acc, t) => acc + (t.valid_items || 0), 0),
    invalidItems: tasks.reduce((acc, t) => acc + (t.invalid_items || 0), 0),
    successRate: tasks.length > 0 ? (tasks.filter(t => t.status === 'completed').length / tasks.length) * 100 : 0
  };

  const uploadMutation = useMutation({
    mutationFn: (data: FormData) => ssrApi.uploadSourceFile(data, (p) => {
      setUploadProgress(Math.round((p.loaded * 100) / p.total));
    }),
    onSuccess: (data) => {
      toast.success('File uploaded. Initiating A2C reconstruction...');
      setSelectedFile(null);
      setUploading(false);
      setUploadProgress(0);
      processMutation.mutate(data.id);
    },
    onError: (err: any) => {
      toast.error(err.response?.data?.message || 'Upload failed');
      setUploading(false);
    },
  });

  const processMutation = useMutation({
    mutationFn: (id: number) => ssrApi.processSourceFile(id),
    onSuccess: (res) => {
      setExpandedTask(res.task_id); // Auto-expand the monitor for the new task
      queryClient.invalidateQueries({ queryKey: ['ssr-ingestion-tasks'] });
    },
  });

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files?.[0]) {
      const file = e.target.files[0];
      setSelectedFile(file);
      // Auto-fill version name from filename if empty
      if (!formData.name) {
        setFormData(prev => ({ ...prev, name: file.name.split('.')[0].replace(/_/g, ' ') }));
      }
    }
  };

  const handleUpload = () => {
    if (!selectedFile) return;
    if (!formData.version_number || !formData.effective_from) {
      toast.error('Please fill in Version Number and Effective Date');
      return;
    }

    setUploading(true);
    const fd = new FormData();
    fd.append('file_path', selectedFile);
    
    // Append metadata for backend organization
    fd.append('name', formData.name);
    fd.append('schedule_type', formData.schedule_type);
    fd.append('department', formData.department);
    fd.append('version_number', formData.version_number);
    fd.append('effective_from', formData.effective_from);
    fd.append('region', formData.region);
    
    uploadMutation.mutate(fd);
  };

  return (
    <WorkspaceShell
      title="SSR Ingestion Pipeline"
      subtitle="Crucial metadata setup and AI-powered reconstruction monitor"
      actions={
        <Button 
          variant="outlined" 
          color="error" 
          size="small" 
          startIcon={<DeleteIcon />}
          onClick={() => { 
            const phrase = window.prompt('CRITICAL: Purge all SSR data? This cannot be undone. \nTo confirm, type the purge phrase (e.g. PURGE-SUBDOMAIN):');
            if (phrase) {
              ssrApi.purgeData(phrase)
                .then((res) => {
                  toast.success(`Successfully deleted ${res.deleted_count} source records.`);
                  queryClient.invalidateQueries();
                })
                .catch((err) => {
                  toast.error(err.response?.data?.message || 'Purge failed. Incorrect confirmation phrase.');
                });
            }
          }}
        >
          Purge Pipeline
        </Button>
      }
    >
      <Box sx={{ p: { xs: 2, md: 3 } }}>
        <Grid container spacing={3}>
          {/* Left: Configuration Form */}
          <Grid item xs={12} lg={5}>
            <Card variant="outlined" sx={{ position: 'sticky', top: 24, borderRadius: 2 }}>
              <Box sx={{ p: 2, bgcolor: '#f8fafc', borderBottom: '1px solid', borderColor: 'divider' }}>
                <Typography variant="subtitle2" sx={{ fontWeight: 800, display: 'flex', alignItems: 'center', gap: 1 }}>
                  <InfoIcon fontSize="small" color="primary" /> SSR SOURCE CONFIGURATION
                </Typography>
              </Box>
              <CardContent sx={{ p: 3 }}>
                <Stack spacing={2.5}>
                  <Box
                    sx={{
                      border: '2px dashed',
                      borderColor: selectedFile ? 'primary.main' : 'divider',
                      borderRadius: 2,
                      p: 3,
                      textAlign: 'center',
                      bgcolor: selectedFile ? alpha(theme.palette.primary.main, 0.02) : '#fbfcfd',
                      cursor: 'pointer',
                      '&:hover': { borderColor: 'primary.main', bgcolor: alpha(theme.palette.primary.main, 0.05) }
                    }}
                    onClick={() => document.getElementById('ssr-file-input')?.click()}
                  >
                    <input type="file" id="ssr-file-input" hidden onChange={handleFileSelect} accept=".pdf,.xlsx,.xls" />
                    <UploadIcon sx={{ fontSize: 32, color: selectedFile ? 'primary.main' : 'text.disabled', mb: 1 }} />
                    <Typography variant="body2" sx={{ fontWeight: 800 }}>
                      {selectedFile ? selectedFile.name : 'Select SSR PDF or Excel'}
                    </Typography>
                    <Typography variant="caption" color="text.secondary">
                      {selectedFile ? `${(selectedFile.size / 1024).toFixed(1)} KB` : 'Supports government standard formats'}
                    </Typography>
                  </Box>

                  <TextField
                    label="Version Name"
                    fullWidth
                    value={formData.name}
                    onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                    placeholder="e.g. PWD Garden SSR 2023"
                  />

                  <Grid container spacing={2}>
                    <Grid item xs={6}>
                      <FormControl fullWidth>
                        <InputLabel>Schedule Type</InputLabel>
                        <Select
                          label="Schedule Type"
                          value={formData.schedule_type}
                          onChange={(e) => setFormData({ ...formData, schedule_type: e.target.value as SSRScheduleType })}
                        >
                          {SCHEDULE_TYPES.map(t => <MenuItem key={t.value} value={t.value}>{t.label}</MenuItem>)}
                        </Select>
                      </FormControl>
                    </Grid>
                    <Grid item xs={6}>
                      <TextField
                        label="Department"
                        fullWidth
                        value={formData.department}
                        onChange={(e) => setFormData({ ...formData, department: e.target.value })}
                      />
                    </Grid>
                  </Grid>

                  <Grid container spacing={2}>
                    <Grid item xs={6}>
                      <TextField
                        label="Version Number"
                        fullWidth
                        required
                        value={formData.version_number}
                        onChange={(e) => setFormData({ ...formData, version_number: e.target.value })}
                        placeholder="e.g. 2023-24"
                      />
                    </Grid>
                    <Grid item xs={6}>
                      <TextField
                        label="Effective From"
                        type="date"
                        fullWidth
                        required
                        InputLabelProps={{ shrink: true }}
                        value={formData.effective_from}
                        onChange={(e) => setFormData({ ...formData, effective_from: e.target.value })}
                      />
                    </Grid>
                  </Grid>

                  <TextField
                    label="Region / Jurisdiction"
                    fullWidth
                    value={formData.region}
                    onChange={(e) => setFormData({ ...formData, region: e.target.value })}
                    placeholder="e.g. Mumbai / All India"
                  />

                  {uploading && (
                    <Box sx={{ width: '100%' }}>
                      <Stack direction="row" justifyContent="space-between" sx={{ mb: 1 }}>
                        <Typography variant="caption" sx={{ fontWeight: 800 }}>Uploading Source...</Typography>
                        <Typography variant="caption" sx={{ fontWeight: 800 }}>{uploadProgress}%</Typography>
                      </Stack>
                      <LinearProgress variant="determinate" value={uploadProgress} sx={{ height: 6, borderRadius: 3 }} />
                    </Box>
                  )}

                  <Button
                    variant="contained"
                    fullWidth
                    size="large"
                    disabled={!selectedFile || uploading}
                    onClick={handleUpload}
                    startIcon={<ProcessIcon />}
                  >
                    Start Processing
                  </Button>
                </Stack>
              </CardContent>
            </Card>
          </Grid>

          {/* Right: Pipeline Dashboard */}
          <Grid item xs={12} lg={7}>
            <Stack spacing={3}>
              {/* Metrics Summary */}
              <Grid container spacing={2}>
                {[
                  { label: 'Ingested Items', value: stats.totalItems, icon: <MetricsIcon />, color: 'primary' },
                  { label: 'Successful', value: stats.validItems, icon: <ValidIcon />, color: 'success' },
                  { label: 'Flagged', value: stats.invalidItems, icon: <InvalidIcon />, color: 'error' },
                ].map((stat, i) => (
                  <Grid item xs={4} key={i}>
                    <Paper variant="outlined" sx={{ p: 2, textAlign: 'center', borderRadius: 2 }}>
                      <Typography variant="caption" color="text.secondary" sx={{ fontWeight: 700, fontSize: '10px', textTransform: 'uppercase' }}>{stat.label}</Typography>
                      <Typography variant="h6" sx={{ fontWeight: 900 }}>{stat.value}</Typography>
                    </Paper>
                  </Grid>
                ))}
              </Grid>

              <Card variant="outlined">
                <Box sx={{ p: 2, bgcolor: '#0f172a', color: 'white', display: 'flex', alignItems: 'center', gap: 1.5, borderRadius: '8px 8px 0 0' }}>
                  <TerminalIcon fontSize="small" sx={{ color: '#10b981' }} />
                  <Typography variant="subtitle2" sx={{ fontWeight: 900, fontSize: '12px', letterSpacing: '0.05em' }}>
                    SSR INGESTION MONITOR v2.0
                  </Typography>
                </Box>
                <CardContent sx={{ p: 0 }}>
                  <Box sx={{ maxHeight: 600, overflowY: 'auto' }}>
                    {tasks.map((task) => (
                      <Box 
                        key={task.id} 
                        sx={{ 
                          borderBottom: '1px solid #f1f5f9',
                          bgcolor: expandedTask === task.id ? alpha(theme.palette.primary.main, 0.02) : 'transparent'
                        }}
                      >
                        <Box 
                          sx={{ 
                            p: 2, 
                            display: 'flex', 
                            alignItems: 'center', 
                            justifyContent: 'space-between',
                            cursor: 'pointer'
                          }}
                          onClick={() => setExpandedTask(expandedTask === task.id ? null : task.id)}
                        >
                          <Stack direction="row" spacing={2} alignItems="center">
                            <FileIcon sx={{ fontSize: 20, color: task.task_type === 'pdf' ? 'error.main' : 'success.main' }} />
                            <Box>
                              <Typography variant="body2" sx={{ fontWeight: 800 }}>{task.file_name}</Typography>
                              <Typography variant="caption" color="text.secondary">
                                {task.task_type.toUpperCase()} • {new Date(task.created_at).toLocaleString()}
                              </Typography>
                            </Box>
                          </Stack>
                          <Stack direction="row" spacing={2} alignItems="center">
                            <StatusChip status={task.status} size="small" />
                            {expandedTask === task.id ? <ExpandLessIcon fontSize="small" /> : <ExpandMoreIcon fontSize="small" />}
                          </Stack>
                        </Box>
                        
                        <Collapse in={expandedTask === task.id}>
                          <Box sx={{ px: 2, pb: 2 }}>
                            {/* In-place progress for active tasks */}
                            {(task.status === 'processing' || task.status === 'pending') && (
                              <Box sx={{ mb: 2, p: 2, bgcolor: alpha(theme.palette.primary.main, 0.05), borderRadius: 1.5 }}>
                                <Stack direction="row" justifyContent="space-between" sx={{ mb: 1 }}>
                                  <Typography variant="caption" sx={{ fontWeight: 800, color: 'primary.main' }}>RECONSTRUCTING LAYOUT...</Typography>
                                  <Typography variant="caption" sx={{ fontWeight: 800 }}>{task.processed_items} items</Typography>
                       

... TRUNCATED. Original file length: 19951 characters ...
```

### File: `frontend/src/pages/ssr/SSRVersionManagerPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Chip,
  IconButton,
  Tooltip,
  Stack,
  Alert,
} from '@mui/material';
import {
  CheckCircle as ActivateIcon,
  Archive as ArchiveIcon,
  Lock as LockIcon,
  Visibility as ViewIcon,
} from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ssrApi } from '../../services/ssrApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import ConfirmDialog from '../../components/common/ConfirmDialog';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import type { SSRVersion } from '../../types/ssr';
import { canUploadSSR } from '../../types/auth';
import { useAuthStore } from '../../stores/authStore';

const SSRVersionManagerPage: React.FC = () => {
  const queryClient = useQueryClient();
  const { user } = useAuthStore();
  const [confirmAction, setConfirmAction] = useState<{
    id: number;
    action: string;
  } | null>(null);

  const { data: versions, isLoading, isError, refetch } = useQuery({
    queryKey: ['ssr-versions'],
    queryFn: () => ssrApi.getVersions({ limit: 100 }),
  });

  const activateMutation = useMutation({
    mutationFn: (id: number) => ssrApi.activateVersion(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ssr-versions'] });
      setConfirmAction(null);
    },
  });

  const columns = [
    { id: 'name', label: 'Version Name' },
    { id: 'version_number', label: 'Version #' },
    { id: 'department', label: 'Department' },
    { id: 'schedule_type', label: 'Type' },
    { id: 'total_items', label: 'Items', align: 'right' as const },
    { id: 'status', label: 'Status', render: (row: SSRVersion) => <StatusChip status={row.status} /> },
    {
      id: 'is_latest',
      label: 'Latest',
      render: (row: SSRVersion) =>
        row.is_latest ? <Chip label="LATEST" size="small" color="primary" variant="outlined" /> : '',
    },
    {
      id: 'actions',
      label: 'Actions',
      render: (row: SSRVersion) => (
        <Stack direction="row" spacing={0.5}>
          {row.status === 'draft' && canUploadSSR(user?.role || 'VIEWER') && (
            <Tooltip title="Activate Version">
              <IconButton
                size="small"
                color="success"
                onClick={() => setConfirmAction({ id: row.id, action: 'activate' })}
              >
                <ActivateIcon fontSize="small" />
              </IconButton>
            </Tooltip>
          )}
          {row.status === 'active' && (
            <Tooltip title="Immutable — Cannot be modified">
              <LockIcon fontSize="small" color="action" />
            </Tooltip>
          )}
          <Tooltip title="View Details">
            <IconButton size="small" onClick={() => {}}>
              <ViewIcon fontSize="small" />
            </IconButton>
          </Tooltip>
        </Stack>
      ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="SSR Version Manager"
        subtitle="Manage SSR version lifecycle — draft, activate, archive"
        breadcrumbs={[{ label: 'SSR Center' }, { label: 'Version Manager' }]}
      />

      {isLoading && <LoadingState />}
      {isError && (
        <ErrorState
          message="Failed to load SSR versions"
          onRetry={() => refetch()}
        />
      )}

      {!isLoading && !isError && (
        <>
          {versions?.some((v: SSRVersion) => v.status === 'active') && (
            <Alert severity="info" sx={{ mb: 2 }}>
              Active SSR versions are <strong>immutable</strong>. They cannot be modified
              because they may be referenced by estimates and tenders.
            </Alert>
          )}

          <DataTable
            columns={columns}
            data={versions || []}
            keyExtractor={(row) => row.id}
          />
        </>
      )}

      <ConfirmDialog
        open={!!confirmAction}
        title={`Confirm ${confirmAction?.action}`}
        message={`Are you sure you want to ${confirmAction?.action} this SSR version? This action may affect existing estimates.`}
        confirmLabel={confirmAction?.action === 'activate' ? 'Activate' : 'Confirm'}
        confirmColor="primary"
        onConfirm={() => {
          if (confirmAction?.action === 'activate') {
            activateMutation.mutate(confirmAction.id);
          }
        }}
        onCancel={() => setConfirmAction(null)}
      />
    </Box>
  );
};

export default SSRVersionManagerPage;

```

### File: `frontend/src/pages/tenders/BidEvaluationPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Alert,
  CircularProgress,
} from '@mui/material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import type { Tender, Bid } from '../../types/tender';

const BidEvaluationPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [selectedTenderId, setSelectedTenderId] = useState<number | null>(null);

  const { data: tenders } = useQuery({
    queryKey: ['tenders-for-eval'],
    queryFn: () => tenderApi.getTenders({ status: 'evaluation', limit: 50 }),
  });

  const evaluateMutation = useMutation({
    mutationFn: (tenderId: number) => tenderApi.evaluateBids(tenderId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tenders-for-eval'] });
    },
  });

  const bidColumns = [
    { id: 'bid_number', label: 'Bid #', width: 130 },
    { id: 'contractor', label: 'Contractor', width: 200, render: (row: Bid) => row.contractor_name || row.contractor },
    {
      id: 'bid_amount',
      label: 'Bid Amount',
      align: 'right' as const,
      width: 140,
      render: (row: Bid) => `₹${(row.bid_amount || 0).toLocaleString()}`,
    },
    {
      id: 'evaluation_score',
      label: 'Score',
      align: 'right' as const,
      width: 80,
      render: (row: Bid) => row.evaluation_score?.toFixed(1) || '—',
    },
    {
      id: 'ranking',
      label: 'Rank',
      align: 'right' as const,
      width: 70,
      render: (row: Bid) =>
        row.ranking ? (row.ranking === 1 ? '🥇' : row.ranking === 2 ? '🥈' : row.ranking === 3 ? '🥉' : `#${row.ranking}`) : '—',
    },
    {
      id: 'status',
      label: 'Status',
      width: 120,
      render: (row: Bid) => <StatusChip status={row.status} />,
    },
  ];

  const selectedTender = tenders?.find((t: Tender) => t.id === selectedTenderId);

  return (
    <Box>
      <PageHeader
        title="Bid Evaluation"
        subtitle="Evaluate and compare bids for tenders under evaluation"
        breadcrumbs={[{ label: 'Tenders' }, { label: 'Bid Evaluation' }]}
        actions={
          selectedTenderId ? (
            <Button
              variant="contained"
              onClick={() => evaluateMutation.mutate(selectedTenderId)}
              disabled={evaluateMutation.isPending}
            >
              {evaluateMutation.isPending ? <CircularProgress size={20} /> : 'Run Evaluation'}
            </Button>
          ) : undefined
        }
      />

      <Card variant="outlined" sx={{ mb: 3, p: 2 }}>
        <FormControl size="small" sx={{ minWidth: 300 }}>
          <InputLabel>Select Tender for Evaluation</InputLabel>
          <Select
            value={selectedTenderId ?? ''}
            label="Select Tender for Evaluation"
            onChange={(e) => setSelectedTenderId(Number(e.target.value))}
          >
            {(tenders || []).map((t: Tender) => (
              <MenuItem key={t.id} value={t.id}>
                {t.tender_number} — {t.title}
              </MenuItem>
            ))}
          </Select>
        </FormControl>
      </Card>

      {evaluateMutation.isSuccess && (
        <Alert severity="success" sx={{ mb: 2 }}>
          Bid evaluation completed successfully. Review the results below.
        </Alert>
      )}

      {selectedTender && (
        <>
          <Typography variant="subtitle2" sx={{ mb: 1 }}>
            Bids for {selectedTender.title}
          </Typography>
          <DataTable
            columns={bidColumns}
            data={selectedTender.bids || []}
            keyExtractor={(row) => row.id}
          />
        </>
      )}

      {!selectedTenderId && (
        <Card variant="outlined" sx={{ p: 4, textAlign: 'center' }}>
          <Typography color="text.secondary">
            Select a tender to view and evaluate bids.
          </Typography>
        </Card>
      )}
    </Box>
  );
};

export default BidEvaluationPage;

```

### File: `frontend/src/pages/tenders/TenderDetailPage.tsx`

```tsx
import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Stack,
  Button,
  Divider,
} from '@mui/material';
import { ArrowBack } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import ErrorState from '../../components/common/ErrorState';
import type { Tender, TenderItem } from '../../types/tender';

const TenderDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const { data: tender, isLoading, isError, refetch } = useQuery({
    queryKey: ['tender', id],
    queryFn: () => tenderApi.getTender(Number(id)),
    enabled: !!id,
  });

  if (isLoading) return <LoadingState />;
  if (isError || !tender) return <ErrorState onRetry={() => refetch()} />;

  const itemColumns = [
    { id: 'item_number', label: '#', width: 60 },
    { id: 'description', label: 'Description', minWidth: 250 },
    { id: 'unit', label: 'Unit', width: 60 },
    { id: 'estimated_quantity', label: 'Est. Qty', align: 'right' as const, width: 90 },
    { id: 'estimated_rate', label: 'Est. Rate', align: 'right' as const, width: 100, render: (row: TenderItem) => `₹${row.estimated_rate?.toLocaleString()}` },
    { id: 'estimated_amount', label: 'Amount', align: 'right' as const, width: 120, render: (row: TenderItem) => `₹${row.estimated_amount?.toLocaleString()}` },
  ];

  return (
    <Box>
      <PageHeader
        title={tender.title}
        subtitle={tender.tender_number}
        breadcrumbs={[
          { label: 'Tenders', href: '/tenders' },
          { label: tender.tender_number },
        ]}
        actions={
          <Button variant="outlined" startIcon={<ArrowBack />} onClick={() => navigate('/tenders')}>
            Back
          </Button>
        }
      />

      <Grid container spacing={2} sx={{ mb: 3 }}>
        <Grid item xs={12} md={8}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Tender Details</Typography>
              <Grid container spacing={2}>
                <Grid item xs={6}>
                  <Typography variant="caption" color="text.secondary">Department</Typography>
                  <Typography variant="body2">{tender.department}</Typography>
                </Grid>
                <Grid item xs={6}>
                  <Typography variant="caption" color="text.secondary">Location</Typography>
                  <Typography variant="body2">{tender.location || '—'}</Typography>
                </Grid>
                <Grid item xs={12}>
                  <Typography variant="caption" color="text.secondary">Work Description</Typography>
                  <Typography variant="body2">{tender.work_description || '—'}</Typography>
                </Grid>
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card variant="outlined">
            <CardContent>
              <Typography variant="subtitle2" gutterBottom>Financials</Typography>
              <Stack spacing={0.5}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Estimated</Typography>
                  <Typography variant="body2">₹{(tender.estimated_amount || 0).toLocaleString()}</Typography>
                </Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Earnest Money</Typography>
                  <Typography variant="body2">₹{(tender.earnest_money || 0).toLocaleString()}</Typography>
                </Box>
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Security Deposit</Typography>
                  <Typography variant="body2">₹{(tender.security_deposit || 0).toLocaleString()}</Typography>
                </Box>
                <Divider sx={{ my: 0.5 }} />
                <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                  <Typography variant="body2" color="text.secondary">Status</Typography>
                  <StatusChip status={tender.status} />
                </Box>
              </Stack>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Typography variant="subtitle2" sx={{ mb: 1 }}>
        Tender Items ({tender.items?.length || 0})
      </Typography>
      <DataTable columns={itemColumns} data={tender.items || []} keyExtractor={(row) => row.id} />
    </Box>
  );
};

export default TenderDetailPage;

```

### File: `frontend/src/pages/tenders/TenderListPage.tsx`

```tsx
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Box } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { tenderApi } from '../../services/tenderApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { Tender } from '../../types/tender';

const TenderListPage: React.FC = () => {
  const navigate = useNavigate();

  const { data: tenders, isLoading } = useQuery({
    queryKey: ['tenders'],
    queryFn: () => tenderApi.getTenders({ limit: 100 }),
  });

  const columns = [
    { id: 'tender_number', label: 'Tender #', width: 150 },
    { id: 'title', label: 'Title', minWidth: 250 },
    { id: 'department', label: 'Department', width: 120 },
    {
      id: 'estimated_amount',
      label: 'Est. Amount',
      align: 'right' as const,
      width: 140,
      render: (row: Tender) =>
        row.estimated_amount ? `₹${row.estimated_amount.toLocaleString()}` : '—',
    },
    {
      id: 'status',
      label: 'Status',
      width: 120,
      render: (row: Tender) => <StatusChip status={row.status} />,
    },
    {
      id: 'is_ssr_based',
      label: 'SSR',
      width: 60,
      render: (row: Tender) => (row.is_ssr_based ? '✓' : '—'),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Tenders"
        subtitle="Manage tenders, bids, and work orders"
        breadcrumbs={[{ label: 'Tenders' }, { label: 'List' }]}
      />

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={tenders || []}
          keyExtractor={(row) => row.id}
          onRowClick={(row) => navigate(`/tenders/${row.id}`)}
        />
      )}
    </Box>
  );
};

export default TenderListPage;

```

### File: `frontend/src/pages/workflow/ApprovalDashboardPage.tsx`

```tsx
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Button,
  Stack,
  TextField,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Tabs,
  Tab,
} from '@mui/material';
import { CheckCircle, Cancel } from '@mui/icons-material';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { workflowApi } from '../../services/workflowApi';
import PageHeader from '../../components/common/PageHeader';
import DataTable from '../../components/common/DataTable';
import StatusChip from '../../components/common/StatusChip';
import LoadingState from '../../components/common/LoadingState';
import type { ApprovalInstance } from '../../types/workflow';

const ApprovalDashboardPage: React.FC = () => {
  const queryClient = useQueryClient();
  const [statusFilter, setStatusFilter] = useState('pending');
  const [actionDialog, setActionDialog] = useState<{
    instanceId: number;
    decision: string;
  } | null>(null);
  const [remarks, setRemarks] = useState('');

  const { data: approvals, isLoading } = useQuery({
    queryKey: ['my-approvals', statusFilter],
    queryFn: () => workflowApi.getMyApprovals(statusFilter),
  });

  const processMutation = useMutation({
    mutationFn: ({
      instanceId,
      decision,
      remarks,
    }: {
      instanceId: number;
      decision: string;
      remarks: string;
    }) => workflowApi.processApproval(instanceId, decision as 'approved' | 'rejected' | 'return', remarks),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['my-approvals'] });
      setActionDialog(null);
      setRemarks('');
    },
  });

  const columns = [
    { id: 'workflow_name', label: 'Workflow', width: 180 },
    { id: 'content_type_name', label: 'Type', width: 120 },
    { id: 'object_id', label: 'Ref #', width: 80 },
    {
      id: 'current_status',
      label: 'Status',
      width: 110,
      render: (row: ApprovalInstance) => <StatusChip status={row.current_status} />,
    },
    {
      id: 'submitted_at',
      label: 'Submitted',
      width: 160,
      render: (row: ApprovalInstance) =>
        row.submitted_at ? new Date(row.submitted_at).toLocaleDateString() : '—',
    },
    { id: 'remarks', label: 'Remarks', minWidth: 200 },
    {
      id: 'actions',
      label: 'Actions',
      width: 200,
      render: (row: ApprovalInstance) =>
        row.current_status === 'pending' ? (
          <Stack direction="row" spacing={0.5}>
            <Button
              size="small"
              variant="outlined"
              color="success"
              startIcon={<CheckCircle />}
              onClick={() => setActionDialog({ instanceId: row.id, decision: 'approved' })}
            >
              Approve
            </Button>
            <Button
              size="small"
              variant="outlined"
              color="error"
              startIcon={<Cancel />}
              onClick={() => setActionDialog({ instanceId: row.id, decision: 'rejected' })}
            >
              Reject
            </Button>
          </Stack>
        ) : (
          <StatusChip status={row.current_status} />
        ),
    },
  ];

  return (
    <Box>
      <PageHeader
        title="Approval Dashboard"
        subtitle="Review and process pending approvals"
        breadcrumbs={[{ label: 'Workflow' }]}
      />

      <Tabs
        value={statusFilter}
        onChange={(_, v) => setStatusFilter(v)}
        sx={{ mb: 2, borderBottom: '1px solid', borderColor: 'divider' }}
      >
        <Tab label="Pending" value="pending" />
        <Tab label="All" value="all" />
      </Tabs>

      {isLoading ? (
        <LoadingState />
      ) : (
        <DataTable
          columns={columns}
          data={approvals || []}
          keyExtractor={(row) => row.id}
        />
      )}

      <Dialog open={!!actionDialog} onClose={() => setActionDialog(null)} maxWidth="sm" fullWidth>
        <DialogTitle>
          {actionDialog?.decision === 'approved' ? 'Approve' : actionDialog?.decision === 'rejected' ? 'Reject' : 'Return'} Request
        </DialogTitle>
        <DialogContent>
          <TextField
            fullWidth
            multiline
            rows={3}
            label="Remarks"
            value={remarks}
            onChange={(e) => setRemarks(e.target.value)}
            sx={{ mt: 1 }}
          />
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setActionDialog(null)}>Cancel</Button>
          <Button
            variant="contained"
            color={actionDialog?.decision === 'approved' ? 'success' : 'error'}
            onClick={() => {
              if (actionDialog) {
                processMutation.mutate({
                  instanceId: actionDialog.instanceId,
                  decision: actionDialog.decision,
                  remarks,
                });
              }
            }}
            disabled={processMutation.isPending}
          >
            {actionDialog?.decision === 'approved' ? 'Confirm Approval' : 'Confirm Rejection'}
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default ApprovalDashboardPage;

```

### File: `frontend/src/routes/AppRoutes.tsx`

```tsx
import React, { Suspense, lazy } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import MainLayout from '../layouts/MainLayout';
import AuthLayout from '../layouts/AuthLayout';
import ProtectedRoute from './ProtectedRoute';
import LoadingState from '../components/common/LoadingState';

// Lazy load pages for performance
const LoginPage = lazy(() => import('../pages/auth/LoginPage'));
const DashboardPage = lazy(() => import('../pages/dashboard/DashboardPage'));
const SSRUploadPage = lazy(() => import('../pages/ssr/SSRUploadPage'));
const SSRExplorerPage = lazy(() => import('../pages/ssr/SSRExplorerPage'));
const SSRVersionManagerPage = lazy(() => import('../pages/ssr/SSRVersionManagerPage'));
const SSRReviewPage = lazy(() => import('../pages/ssr/SSRReviewPage'));
const SSRExtractedTablesPage = lazy(() => import('../pages/ssr/SSRExtractedTablesPage'));
const SSRFileDatasetPage = lazy(() => import('../pages/ssr/SSRFileDatasetPage'));
const EstimateListPage = lazy(() => import('../pages/estimates/EstimateListPage'));
const EstimateWizardPage = lazy(() => import('../pages/estimates/EstimateWizardPage'));
const EstimateDetailPage = lazy(() => import('../pages/estimates/EstimateDetailPage'));
const TenderListPage = lazy(() => import('../pages/tenders/TenderListPage'));
const TenderDetailPage = lazy(() => import('../pages/tenders/TenderDetailPage'));
const BidEvaluationPage = lazy(() => import('../pages/tenders/BidEvaluationPage'));
const ApprovalDashboardPage = lazy(() => import('../pages/workflow/ApprovalDashboardPage'));
const MeasurementBookPage = lazy(() => import('../pages/billing/MeasurementBookPage'));
const RABillPage = lazy(() => import('../pages/billing/RABillPage'));
const AnalyticsPage = lazy(() => import('../pages/analytics/AnalyticsPage'));
const DocumentsPage = lazy(() => import('../pages/documents/DocumentsPage'));

const AppRoutes: React.FC = () => (
  <Suspense fallback={<LoadingState fullScreen />}>
    <Routes>
      <Route element={<AuthLayout />}>
        <Route path="/login" element={<LoginPage />} />
      </Route>

      <Route
        element={
          <ProtectedRoute>
            <MainLayout />
          </ProtectedRoute>
        }
      >
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/ssr/upload" element={<SSRUploadPage />} />
        <Route path="/ssr/explorer" element={<SSRExplorerPage />} />
        <Route path="/ssr/versions" element={<SSRVersionManagerPage />} />
        <Route path="/ssr/review" element={<SSRReviewPage />} />
        <Route path="/ssr/extracted-tables" element={<SSRExtractedTablesPage />} />
        <Route path="/ssr/file-datasets" element={<SSRFileDatasetPage />} />
        <Route path="/estimates" element={<EstimateListPage />} />
        <Route path="/estimates/create" element={<EstimateWizardPage />} />
        <Route path="/estimates/:id" element={<EstimateDetailPage />} />
        <Route path="/tenders" element={<TenderListPage />} />
        <Route path="/tenders/:id" element={<TenderDetailPage />} />
        <Route path="/tenders/bid-evaluation" element={<BidEvaluationPage />} />
        <Route path="/workflow" element={<ApprovalDashboardPage />} />
        <Route path="/billing/measurement-books" element={<MeasurementBookPage />} />
        <Route path="/billing/ra-bills" element={<RABillPage />} />
        <Route path="/analytics" element={<AnalyticsPage />} />
        <Route path="/documents" element={<DocumentsPage />} />
      </Route>

      <Route path="/" element={<Navigate to="/dashboard" replace />} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  </Suspense>
);

export default AppRoutes;

```

### File: `frontend/src/routes/ProtectedRoute.tsx`

```tsx
import React from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../stores/authStore';

interface ProtectedRouteProps {
  children: React.ReactElement;
  requiredRole?: string[];
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  requiredRole,
}) => {
  const { isAuthenticated, user } = useAuthStore();
  const location = useLocation();

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  if (requiredRole && user && !requiredRole.includes(user.role)) {
    return <Navigate to="/dashboard" replace />;
  }

  return children;
};

export default ProtectedRoute;

```

### File: `frontend/src/services/aiApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  AIConversation,
  AIConversationDetail,
  AIMessage,
} from '../types/ai';

export const aiApi = {
  createConversation: async (
    type: string = 'general',
    title: string = 'New Conversation'
  ): Promise<AIConversation> => {
    const { data } = await apiClient.post<any>(
      '/ai/conversations/new_conversation/',
      { type, title }
    );
    return handleApiResponse<AIConversation>(data);
  },

  getConversations: async (): Promise<AIConversation[]> => {
    const { data } = await apiClient.get<any>(
      '/ai/conversations/'
    );
    return handleApiResponse<AIConversation[]>(data) || [];
  },

  sendMessage: async (
    conversationId: number,
    message: string
  ): Promise<AIMessage> => {
    const { data } = await apiClient.post<any>(
      `/ai/conversations/${conversationId}/send_message/`,
      { message }
    );
    return handleApiResponse<AIMessage>(data);
  },

  getConversation: async (id: number): Promise<AIConversationDetail> => {
    const { data } = await apiClient.get<any>(
      `/ai/conversations/${id}/`
    );
    return handleApiResponse<AIConversationDetail>(data);
  },

  findSSRItems: async (
    query: string,
    filters?: Record<string, unknown>
  ): Promise<any[]> => {
    const { data } = await apiClient.post<any>(
      '/ai/ssr-queries/find_items/',
      { query, filters }
    );
    const results = handleApiResponse<any[]>(data);
    return Array.isArray(results) ? results : [];
  },
};

```

### File: `frontend/src/services/analyticsApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type { DashboardStats, BudgetVsActual, RateTrend } from '../types/analytics';

export const analyticsApi = {
  getDashboardStats: async (): Promise<DashboardStats> => {
    const { data } = await apiClient.get<any>(
      '/analytics/dashboard/'
    );
    return handleApiResponse<DashboardStats>(data);
  },

  getBudgetVsActual: async (): Promise<BudgetVsActual[]> => {
    const { data } = await apiClient.get<any>(
      '/analytics/budget-vs-actual/'
    );
    return handleApiResponse<BudgetVsActual[]>(data) || [];
  },

  getRateTrends: async (category?: string): Promise<RateTrend[]> => {
    const { data } = await apiClient.get<any>(
      '/analytics/rate-trends/',
      { params: { category } }
    );
    return handleApiResponse<RateTrend[]>(data) || [];
  },
};

```

### File: `frontend/src/services/api.ts`

```typescript
import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
});

export default api;

```

### File: `frontend/src/services/apiClient.ts`

```typescript
import axios, { AxiosError, InternalAxiosRequestConfig } from 'axios';
import toast from 'react-hot-toast';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api/v1';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

let isRefreshing = false;
let failedQueue: Array<{
  resolve: (token: string) => void;
  reject: (error: unknown) => void;
}> = [];

const processQueue = (error: unknown, token: string | null = null) => {
  failedQueue.forEach((prom) => {
    if (error) {
      prom.reject(error);
    } else if (token) {
      prom.resolve(token);
    }
  });
  failedQueue = [];
};

apiClient.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('access_token');
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

apiClient.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const originalRequest = error.config as InternalAxiosRequestConfig & {
      _retry?: boolean;
    };

    if (error.response?.status === 401 && !originalRequest._retry) {
      const refreshToken = localStorage.getItem('refresh_token');

      if (!refreshToken) {
        clearAuthAndRedirect();
        return Promise.reject(error);
      }

      if (isRefreshing) {
        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject });
        }).then((token) => {
          if (originalRequest.headers) {
            originalRequest.headers.Authorization = `Bearer ${token}`;
          }
          return apiClient(originalRequest);
        });
      }

      originalRequest._retry = true;
      isRefreshing = true;

      try {
        const { data } = await axios.post(`${API_BASE_URL}/auth/refresh/`, {
          refresh: refreshToken,
        });

        localStorage.setItem('access_token', data.access);

        if (data.refresh) {
          localStorage.setItem('refresh_token', data.refresh);
        }

        processQueue(null, data.access);

        if (originalRequest.headers) {
          originalRequest.headers.Authorization = `Bearer ${data.access}`;
        }

        return apiClient(originalRequest);
      } catch (refreshError) {
        processQueue(refreshError, null);
        clearAuthAndRedirect();
        return Promise.reject(refreshError);
      } finally {
        isRefreshing = false;
      }
    }

    const message = extractErrorMessage(error);
    if (error.response?.status !== 401 && message) {
      toast.error(message, { duration: 4000 });
    }

    return Promise.reject(error);
  }
);

function extractErrorMessage(error: AxiosError): string {
  const data = error.response?.data as Record<string, unknown> | undefined;
  if (data?.error && typeof data.error === 'string') return data.error;
  if (data?.detail && typeof data.detail === 'string') return data.detail;
  if (error.message) return error.message;
  return 'An unexpected error occurred';
}

export function handleApiResponse<T>(data: any): T {
  if (data.results) return data.results as T;
  if (data.data !== undefined) return data.data as T;
  return data as T;
}

function clearAuthAndRedirect() {
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
  localStorage.removeItem('user');
  if (window.location.pathname !== '/login') {
    window.location.href = '/login';
  }
}

export default apiClient;

```

### File: `frontend/src/services/authApi.ts`

```typescript
import apiClient from './apiClient';
import type { TokenResponse, User } from '../types/auth';

export const authApi = {
  login: async (username: string, password: string): Promise<TokenResponse> => {
    const { data } = await apiClient.post<TokenResponse>('/auth/token/', {
      username,
      password,
    });
    return data;
  },

  refreshToken: async (refresh: string): Promise<TokenResponse> => {
    const { data } = await apiClient.post<TokenResponse>('/auth/refresh/', {
      refresh,
    });
    return data;
  },

  getProfile: async (): Promise<User> => {
    const { data } = await apiClient.get<{ success: true; data: User }>(
      '/core/me/'
    );
    return data.data || data;
  },
};

```

### File: `frontend/src/services/billingApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  MeasurementBook,
  RABill,
} from '../types/billing';
import type { PaginationParams } from '../types/api';

export const billingApi = {
  getMeasurementBooks: async (
    params?: PaginationParams & { work_order_id?: number }
  ): Promise<MeasurementBook[]> => {
    const { data } = await apiClient.get<any>(
      '/billing/measurement-books/',
      { params }
    );
    return handleApiResponse<MeasurementBook[]>(data) || [];
  },

  createMeasurementBook: async (
    workOrderId: number,
    mbData: {
      period_from: string;
      period_to: string;
      items: Array<{
        work_order_item_id: number;
        current_quantity: number;
        location: string;
      }>;
    }
  ): Promise<MeasurementBook> => {
    const { data } = await apiClient.post<any>(
      '/billing/measurement-books/create_from_workorder/',
      { work_order_id: workOrderId, ...mbData }
    );
    return handleApiResponse<MeasurementBook>(data);
  },

  getRABills: async (params?: PaginationParams): Promise<RABill[]> => {
    const { data } = await apiClient.get<any>(
      '/billing/ra-bills/',
      { params }
    );
    return handleApiResponse<RABill[]>(data) || [];
  },

  createRABill: async (mbId: number): Promise<RABill> => {
    const { data } = await apiClient.post<any>(
      '/billing/ra-bills/create_from_mb/',
      { mb_id: mbId }
    );
    return handleApiResponse<RABill>(data);
  },
};

```

### File: `frontend/src/services/documentApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';

export interface DocumentUploadResponse {
  message: string;
  document: {
    id: number;
    file: string;
    document_type: string;
    status: string;
    created_at: string;
  };
}

export const documentApi = {
  uploadDocument: async (
    file: File,
    documentType: string = 'OTHER'
  ): Promise<DocumentUploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('document_type', documentType);

    const { data } = await apiClient.post<any>(
      '/documents/upload/',
      formData,
      {
        timeout: 120000,
      }
    );
    return handleApiResponse<DocumentUploadResponse>(data);
  },

  getDocument: async (id: number): Promise<any> => {
    const { data } = await apiClient.get<any>(`/documents/${id}/`);
    return handleApiResponse<any>(data);
  },
};

```

### File: `frontend/src/services/estimateApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  ProjectEstimate,
  BOQItem,
  CreateEstimateRequest,
  AddBOQItemRequest,
} from '../types/estimate';
import type { PaginationParams } from '../types/api';

export const estimateApi = {
  getEstimates: async (
    params?: PaginationParams & { status?: string }
  ): Promise<ProjectEstimate[]> => {
    const { data } = await apiClient.get<any>(
      '/estimator/estimates/',
      { params }
    );
    return handleApiResponse<ProjectEstimate[]>(data) || [];
  },

  getEstimate: async (id: number): Promise<ProjectEstimate> => {
    const { data } = await apiClient.get<any>(
      `/estimator/estimates/${id}/`
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  createEstimate: async (
    estimateData: CreateEstimateRequest
  ): Promise<ProjectEstimate> => {
    const { data } = await apiClient.post<any>(
      '/estimator/estimates/',
      estimateData
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  updateEstimate: async (
    id: number,
    estimateData: Partial<ProjectEstimate>
  ): Promise<ProjectEstimate> => {
    const { data } = await apiClient.patch<any>(
      `/estimator/estimates/${id}/`,
      estimateData
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  lockEstimate: async (
    id: number,
    authority: string,
    reason: string
  ): Promise<ProjectEstimate> => {
    const { data } = await apiClient.post<any>(
      `/estimator/estimates/${id}/lock/`,
      { authority, reason }
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  submitEstimate: async (id: number): Promise<ProjectEstimate> => {
    const { data } = await apiClient.post<any>(
      `/estimator/estimates/${id}/submit/`
    );
    return handleApiResponse<ProjectEstimate>(data);
  },

  // BOQ Items
  addBOQItem: async (
    estimateId: number,
    itemData: AddBOQItemRequest
  ): Promise<BOQItem> => {
    const { data } = await apiClient.post<any>(
      `/estimator/estimates/${estimateId}/boq-items/`,
      itemData
    );
    return handleApiResponse<BOQItem>(data);
  },

  updateBOQItem: async (
    estimateId: number,
    itemId: number,
    itemData: Partial<BOQItem>
  ): Promise<BOQItem> => {
    const { data } = await apiClient.patch<any>(
      `/estimator/estimates/${estimateId}/boq-items/${itemId}/`,
      itemData
    );
    return handleApiResponse<BOQItem>(data);
  },

  deleteBOQItem: async (
    estimateId: number,
    itemId: number
  ): Promise<void> => {
    await apiClient.delete(
      `/estimator/estimates/${estimateId}/boq-items/${itemId}/`
    );
  },

  searchSSRItems: async (
    query: string,
    department?: string
  ): Promise<any[]> => {
    const { data } = await apiClient.get<any>('/estimator/ssr-search/', {
      params: { query, department },
    });
    return handleApiResponse<any[]>(data) || [];
  },
};

```

### File: `frontend/src/services/ssrApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  SSRSourceFile,
  SSRVersion,
  SSRItem,
  SSRSheet,
  SSRIngestionTask,
  SSRItemStaging,
  PromotionResult,
  ExplorerRowData,
  SSRFileDataset,
  SSRTableGroup,
  SSRNormalizedTableRow,
} from '../types/ssr';
import type { PaginationParams } from '../types/api';

export const ssrApi = {
  // Source files
  uploadSourceFile: async (
    formData: FormData,
    onUploadProgress?: (progressEvent: any) => void
  ): Promise<SSRSourceFile> => {
    const { data } = await apiClient.post<any>(
      '/ssr/source-files/',
      formData,
      {
        headers: {},
        timeout: 120000,
        onUploadProgress,
      }
    );
    return handleApiResponse<SSRSourceFile>(data);
  },

  getSourceFiles: async (
    params?: PaginationParams
  ): Promise<SSRSourceFile[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/source-files/',
      { params }
    );
    return handleApiResponse<SSRSourceFile[]>(data) || [];
  },

  processSourceFile: async (
    sourceFileId: number
  ): Promise<{ task_id: number }> => {
    const { data } = await apiClient.post<any>(
      `/ssr/source-files/${sourceFileId}/process/`
    );
    return handleApiResponse<{ task_id: number }>(data);
  },
  purgeData: async (confirmPhrase: string): Promise<{ deleted_count: number }> => {
    const { data } = await apiClient.post<any>(
      '/ssr/source-files/purge/',
      { confirm_phrase: confirmPhrase }
    );
    return handleApiResponse<{ deleted_count: number }>(data);
  },

  getSheets: async (
    sourceFileId: number
  ): Promise<{ source_file: SSRSourceFile; sheets: SSRSheet[] }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/source-files/${sourceFileId}/sheets/`
    );
    return handleApiResponse<{ source_file: SSRSourceFile; sheets: SSRSheet[] }>(data);
  },

  getSheetData: async (
    sheetId: number,
    params?: { limit?: number; offset?: number }
  ): Promise<{ rows: ExplorerRowData[]; count: number }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/sheets/${sheetId}/data/`,
      { params }
    );
    const results = handleApiResponse<ExplorerRowData[]>(data);
    return { 
      rows: Array.isArray(results) ? results : [], 
      count: data.count ?? (Array.isArray(results) ? results.length : 0) 
    };
  },

  // Versions
  getVersions: async (
    params?: PaginationParams & { status?: string; schedule_type?: string }
  ): Promise<SSRVersion[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/versions/',
      { params }
    );
    return handleApiResponse<SSRVersion[]>(data) || [];
  },

  getVersion: async (id: number): Promise<SSRVersion> => {
    const { data } = await apiClient.get<any>(
      `/ssr/versions/${id}/`
    );
    return handleApiResponse<SSRVersion>(data);
  },

  activateVersion: async (id: number): Promise<void> => {
    await apiClient.post(`/ssr/versions/${id}/activate/`);
  },

  createRevision: async (
    id: number,
    revisionData: { name?: string; version_number?: string; version_code?: string }
  ): Promise<SSRVersion> => {
    const { data } = await apiClient.post<any>(
      `/ssr/versions/${id}/create-revision/`,
      revisionData
    );
    return handleApiResponse<SSRVersion>(data);
  },

  // Items
  getItems: async (
    params?: PaginationParams & {
      version?: number;
      category?: string;
      chapter?: string;
    }
  ): Promise<SSRItem[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/items/',
      { params }
    );
    return handleApiResponse<SSRItem[]>(data) || [];
  },

  searchItems: async (query: string): Promise<SSRItem[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/explorer/search/',
      { params: { q: query } }
    );
    const results = handleApiResponse<any>(data);
    return Array.isArray(results) ? results : results.items || [];
  },

  // Staging / Review
  getStagingItems: async (
    params?: PaginationParams & {
      task_id?: number;
      review_status?: string;
      min_confidence?: number;
    }
  ): Promise<SSRItemStaging[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/staging-items/',
      { params }
    );
    return handleApiResponse<SSRItemStaging[]>(data) || [];
  },

  getReviewQueue: async (
    params?: PaginationParams & { task_id?: number; min_confidence?: number }
  ): Promise<SSRItemStaging[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/staging-items/review_queue/',
      { params }
    );
    return handleApiResponse<SSRItemStaging[]>(data) || [];
  },

  bulkReview: async (
    stagingIds: number[],
    action: 'review' | 'reject'
  ): Promise<{ updated_count: number; new_status: string }> => {
    const { data } = await apiClient.post<any>(
      '/ssr/staging-items/bulk_review/',
      { staging_ids: stagingIds, action }
    );
    return handleApiResponse<{ updated_count: number; new_status: string }>(data);
  },

  bulkPromote: async (
    stagingIds: number[],
    versionId: number
  ): Promise<PromotionResult> => {
    const { data } = await apiClient.post<any>(
      '/ssr/staging-items/bulk_promote/',
      { staging_ids: stagingIds, version_id: versionId }
    );
    return handleApiResponse<PromotionResult>(data);
  },

  aiReconstruct: async (taskId: number): Promise<void> => {
    await apiClient.post('/ssr/staging-items/ai_reconstruct/', {
      task_id: taskId,
    });
  },

  // Ingestion tasks
  getIngestionTasks: async (
    params?: PaginationParams
  ): Promise<SSRIngestionTask[]> => {
    const { data } = await apiClient.get<any>(
      '/ssr/ingestion-tasks/',
      { params }
    );
    return handleApiResponse<SSRIngestionTask[]>(data) || [];
  },

  getIngestionTask: async (id: number): Promise<SSRIngestionTask> => {
    const { data } = await apiClient.get<any>(
      `/ssr/ingestion-tasks/${id}/`
    );
    return handleApiResponse<SSRIngestionTask>(data);
  },

  getPdfPages: async (sourceFileId: number): Promise<any[]> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/source-files/${sourceFileId}/pdf-pages/`
    );
    return handleApiResponse<any[]>(data) || [];
  },

  getPageData: async (pageId: number): Promise<{ 
    page: any; 
    tables: any[]; 
    layout_tables: any[];
    extracted_tables: any[];
  }> => {
    const { data } = await apiClient.get<any>(
      `/ssr/explorer/pages/${pageId}/data/`
    );
    return handleApiResponse<{ 
      page: any; 
      tables: any[]; 
      layout_tables: any[];
      extracted_tables: any[];
    }>(data);
  },

  explorer: {
    extractedTables: async (
      sourceFileId: number,
      params?: { page?: number; type?: string }
    ) => {
      const { data } = await apiClient.get<any>(
        `/ssr/explorer/source-files/${sourceFileId}/extracted-tables/`,
        { params }
      );
      return data; // Return raw response because it has 'success', 'data', 'source_file'
    },

    extractedTableDetail: async (tableId: number) => {
      const { data } = await apiClient.get<any>(
        `/ssr/explorer/extracted-tables/${tableId}/`
      );
      return data;
    },
  },

  dataset: {
    list: async (params?: PaginationParams) => {
      const { data } = await apiClient.get<any>('/ssr/file-datasets/', { params });
      return handleApiResponse<SSRFileDataset[]>(data) || [];
    },
    get: async (id: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/${id}/`);
      return handleApiResponse<SSRFileDataset>(data);
    },
    getBySourceFile: async (sourceFileId: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/source-files/${sourceFileId}/summary/`);
      return handleApiResponse<SSRFileDataset | null>(data);
    },
    build: async (sourceFileId: number) => {
      const { data } = await apiClient.post<any>(
        `/ssr/file-datasets/source-files/${sourceFileId}/build/`, 
        {},
        { timeout: 180000 } // Long timeout for build initialization
      );
      return handleApiResponse<any>(data);
    },
    stop: async (datasetId: number) => {
      const { data } = await apiClient.post<any>(`/ssr/file-datasets/${datasetId}/stop/`);
      return handleApiResponse<any>(data);
    },
    getGroups: async (id: number) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/${id}/groups/`);
      return handleApiResponse<SSRTableGroup[]>(data) || [];
    },
    getGroupRows: async (groupId: number, params?: PaginationParams & { search?: string; page_number?: number; item_no?: string }) => {
      const { data } = await apiClient.get<any>(`/ssr/file-datasets/groups/${groupId}/rows/`, { params });
      return {
        rows: handleApiResponse<SSRNormalizedTableRow[]>(data) || [],
        count: data.count || 0
      };
    }
  },
};

```

### File: `frontend/src/services/tenderApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  Tender,
  Contractor,
  Bid,
  WorkOrder,
} from '../types/tender';
import type { PaginationParams } from '../types/api';

export const tenderApi = {
  getTenders: async (
    params?: PaginationParams & { status?: string }
  ): Promise<Tender[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/tenders/',
      { params }
    );
    return handleApiResponse<Tender[]>(data) || [];
  },

  getTender: async (id: number): Promise<Tender> => {
    const { data } = await apiClient.get<any>(
      `/tender/tenders/${id}/`
    );
    return handleApiResponse<Tender>(data);
  },

  createTenderFromEstimate: async (
    estimateId: number,
    tenderData: { title?: string; work_description?: string }
  ): Promise<Tender> => {
    const { data } = await apiClient.post<any>(
      '/tender/tenders/create-from-estimate/',
      { estimate_id: estimateId, ...tenderData }
    );
    return handleApiResponse<Tender>(data);
  },

  evaluateBids: async (tenderId: number): Promise<any> => {
    const { data } = await apiClient.post<any>(
      `/tender/tenders/${tenderId}/evaluate_bids/`
    );
    return handleApiResponse<any>(data);
  },

  getContractors: async (
    params?: PaginationParams
  ): Promise<Contractor[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/contractors/',
      { params }
    );
    return handleApiResponse<Contractor[]>(data) || [];
  },

  getBids: async (params?: PaginationParams): Promise<Bid[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/bids/',
      { params }
    );
    return handleApiResponse<Bid[]>(data) || [];
  },

  getWorkOrders: async (params?: PaginationParams): Promise<WorkOrder[]> => {
    const { data } = await apiClient.get<any>(
      '/tender/work-orders/',
      { params }
    );
    return handleApiResponse<WorkOrder[]>(data) || [];
  },
};

```

### File: `frontend/src/services/workflowApi.ts`

```typescript
import apiClient, { handleApiResponse } from './apiClient';
import type {
  ApprovalInstance,
  Notification,
} from '../types/workflow';

export const workflowApi = {
  getMyApprovals: async (
    status?: string
  ): Promise<ApprovalInstance[]> => {
    const { data } = await apiClient.get<any>(
      '/workflow/approvals/my_approvals/',
      { params: { status } }
    );
    return handleApiResponse<ApprovalInstance[]>(data) || [];
  },

  processApproval: async (
    instanceId: number,
    decision: 'approved' | 'rejected' | 'return',
    remarks: string
  ): Promise<ApprovalInstance> => {
    const { data } = await apiClient.post<any>(
      `/workflow/approvals/${instanceId}/process_approval/`,
      { decision, remarks }
    );
    return handleApiResponse<ApprovalInstance>(data);
  },

  getNotifications: async (): Promise<Notification[]> => {
    const { data } = await apiClient.get<any>(
      '/workflow/notifications/'
    );
    return handleApiResponse<Notification[]>(data) || [];
  },

  markNotificationsRead: async (): Promise<void> => {
    await apiClient.post('/workflow/notifications/mark_read/');
  },
};

```

### File: `frontend/src/stores/authStore.ts`

```typescript
import { create } from 'zustand';
import type { User } from '../types/auth';
import { authApi } from '../services/authApi';

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (username: string, password: string) => Promise<void>;
  logout: () => void;
  loadProfile: () => Promise<void>;
  initialize: () => void;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: null,
  isAuthenticated: !!localStorage.getItem('access_token'),
  isLoading: false,

  login: async (username: string, password: string) => {
    set({ isLoading: true });
    try {
      const tokenData = await authApi.login(username, password);
      localStorage.setItem('access_token', tokenData.access);
      localStorage.setItem('refresh_token', tokenData.refresh);

      const profile = await authApi.getProfile();
      localStorage.setItem('user', JSON.stringify(profile));

      set({ user: profile, isAuthenticated: true, isLoading: false });
    } catch (error) {
      set({ isLoading: false });
      throw error;
    }
  },

  logout: () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user');
    set({ user: null, isAuthenticated: false });
    window.location.href = '/login';
  },

  loadProfile: async () => {
    try {
      const profile = await authApi.getProfile();
      localStorage.setItem('user', JSON.stringify(profile));
      set({ user: profile });
    } catch {
      get().logout();
    }
  },

  initialize: () => {
    const storedUser = localStorage.getItem('user');
    if (storedUser) {
      try {
        const user = JSON.parse(storedUser) as User;
        set({ user, isAuthenticated: true });
      } catch {
        set({ isAuthenticated: false });
      }
    }
  },
}));

```

### File: `frontend/src/stores/tenantStore.ts`

```typescript
import { create } from 'zustand';
import type { TenantInfo } from '../types/auth';

interface TenantState {
  currentTenant: TenantInfo | null;
  setTenant: (tenant: TenantInfo) => void;
  clearTenant: () => void;
}

export const useTenantStore = create<TenantState>((set) => ({
  currentTenant: null,

  setTenant: (tenant: TenantInfo) => {
    set({ currentTenant: tenant });
  },

  clearTenant: () => {
    set({ currentTenant: null });
  },
}));

```

### File: `frontend/src/stores/uiStore.ts`

```typescript
import { create } from 'zustand';

interface UIState {
  sidebarOpen: boolean;
  sidebarCollapsed: boolean;
  copilotOpen: boolean;
  toggleSidebar: () => void;
  setSidebarOpen: (open: boolean) => void;
  toggleSidebarCollapsed: () => void;
  setCopilotOpen: (open: boolean) => void;
}

export const useUIStore = create<UIState>((set) => ({
  sidebarOpen: false,
  sidebarCollapsed: false,
  copilotOpen: false,

  toggleSidebar: () => set((s) => ({ sidebarOpen: !s.sidebarOpen })),
  setSidebarOpen: (open) => set({ sidebarOpen: open }),
  toggleSidebarCollapsed: () =>
    set((s) => ({ sidebarCollapsed: !s.sidebarCollapsed })),
  setCopilotOpen: (open) => set({ copilotOpen: open }),
}));

```

### File: `frontend/src/theme.ts`

```typescript
import { createTheme, alpha } from '@mui/material/styles';

const primaryMain = '#2563eb'; // Royal Blue
const secondaryMain = '#64748b'; // Slate
const backgroundDefault = '#f8fafc'; // Very light grey/blue

export const theme = createTheme({
  palette: {
    primary: {
      main: primaryMain,
      light: alpha(primaryMain, 0.1),
      dark: '#1d4ed8',
    },
    secondary: {
      main: secondaryMain,
      light: alpha(secondaryMain, 0.1),
      dark: '#475569',
    },
    background: {
      default: backgroundDefault,
      paper: '#ffffff',
    },
    text: {
      primary: '#0f172a',
      secondary: '#475569',
    },
    divider: '#e2e8f0',
  },
  typography: {
    fontFamily: '"Inter", "Outfit", "system-ui", "sans-serif"',
    h1: { fontSize: '2.5rem', fontWeight: 800, letterSpacing: '-0.02em' },
    h2: { fontSize: '2rem', fontWeight: 800, letterSpacing: '-0.02em' },
    h3: { fontSize: '1.75rem', fontWeight: 700, letterSpacing: '-0.02em' },
    h4: { fontSize: '1.5rem', fontWeight: 700, letterSpacing: '-0.02em' },
    h5: { fontSize: '1.25rem', fontWeight: 700 },
    h6: { fontSize: '1rem', fontWeight: 700 },
    subtitle1: { fontSize: '1rem', fontWeight: 600 },
    subtitle2: { fontSize: '0.875rem', fontWeight: 600 },
    body1: { fontSize: '1rem', lineHeight: 1.6 },
    body2: { fontSize: '0.875rem', lineHeight: 1.6 },
    caption: { fontSize: '0.75rem', fontWeight: 500 },
    button: { textTransform: 'none', fontWeight: 600 },
  },
  shape: {
    borderRadius: 8,
  },
  components: {
    MuiCssBaseline: {
      styleOverrides: {
        body: {
          scrollbarWidth: 'thin',
          '&::-webkit-scrollbar': {
            width: '8px',
            height: '8px',
          },
          '&::-webkit-scrollbar-track': {
            background: 'transparent',
          },
          '&::-webkit-scrollbar-thumb': {
            background: '#cbd5e1',
            borderRadius: '4px',
          },
          '&::-webkit-scrollbar-thumb:hover': {
            background: '#94a3b8',
          },
        },
      },
    },
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: '8px',
          padding: '8px 16px',
          boxShadow: 'none',
          '&:hover': {
            boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)',
          },
        },
        containedPrimary: {
          background: `linear-gradient(135deg, ${primaryMain} 0%, #1d4ed8 100%)`,
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: '12px',
          boxShadow: '0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)',
          border: '1px solid #e2e8f0',
        },
      },
    },
    MuiPaper: {
      styleOverrides: {
        outlined: {
          borderColor: '#e2e8f0',
        },
      },
    },
    MuiTableCell: {
      styleOverrides: {
        root: {
          padding: '8px 12px',
          borderColor: '#e2e8f0',
        },
        head: {
          fontWeight: 700,
          backgroundColor: '#f8fafc',
          color: '#475569',
          fontSize: '0.75rem',
          textTransform: 'uppercase',
          letterSpacing: '0.05em',
        },
      },
    },
    MuiTextField: {
      defaultProps: {
        size: 'small',
        variant: 'outlined',
      },
    },
    MuiSelect: {
      defaultProps: {
        size: 'small',
      },
    },
    MuiListItemButton: {
      styleOverrides: {
        root: {
          borderRadius: '8px',
          margin: '2px 8px',
        },
      },
    },
    MuiChip: {
      styleOverrides: {
        root: {
          fontWeight: 600,
          borderRadius: '6px',
        },
      },
    },
    MuiTab: {
      styleOverrides: {
        root: {
          textTransform: 'none',
          fontWeight: 600,
          minHeight: '48px',
        },
      },
    },
  },
});

```

### File: `frontend/src/types/ai.ts`

```typescript
export interface AIConversation {
  id: number;
  conversation_id: string;
  conversation_type: string;
  title: string;
  is_active: boolean;
  total_messages: number;
  total_tokens: number;
  actual_cost: number;
  created_at: string;
  last_activity: string;
}

export interface AIMessage {
  id: number;
  conversation: number;
  message_type: 'user' | 'assistant' | 'system' | 'error';
  content: string;
  formatted_content: string;
  model_used: string;
  prompt_tokens: number;
  completion_tokens: number;
  total_tokens: number;
  confidence_score: number;
  response_time_ms: number;
  citations: unknown[];
  suggested_actions: unknown[];
  created_at: string;
}

export interface AIConversationDetail extends AIConversation {
  messages: AIMessage[];
}

```

### File: `frontend/src/types/analytics.ts`

```typescript
export interface DashboardStats {
  tenants: number;
  tenders: number;
  estimates: number;
  active_ssr_versions: number;
}

export interface BudgetVsActual {
  project_name: string;
  budget: number;
  actual: number;
}

export interface RateTrend {
  category: string;
  year: number;
  avg_rate: number;
  growth_pct: number;
}

```

### File: `frontend/src/types/api.ts`

```typescript
export interface ApiSuccessResponse<T> {
  success: true;
  data: T;
  message?: string;
}

export interface ApiErrorResponse {
  success: false;
  error: string;
  detail?: Record<string, unknown>;
}

export type ApiResponse<T> = ApiSuccessResponse<T> | ApiErrorResponse;

export interface PaginatedData<T> {
  count: number;
  results: T[];
  next: string | null;
  previous: string | null;
}

export interface PaginationParams {
  limit?: number;
  offset?: number;
  search?: string;
  ordering?: string;
}

export interface ApiListResponse<T> {
  success: true;
  data: T[];
  count?: number;
  message?: string;
}

```

### File: `frontend/src/types/auth.ts`

```typescript
export interface LoginRequest {
  username: string;
  password: string;
}

export interface TokenResponse {
  access: string;
  refresh: string;
}

export interface User {
  id: number;
  username: string;
  email: string;
  role: UserRole;
  department: string;
  phone: string;
  tenant: TenantInfo;
  is_staff: boolean;
  is_superuser: boolean;
}

export type UserRole =
  | 'ADMIN'
  | 'CE'
  | 'SE'
  | 'EE'
  | 'AE'
  | 'JE'
  | 'CONTRACTOR'
  | 'VIEWER';

export interface TenantInfo {
  id: number;
  name: string;
  schema_name: string;
  tier: string;
  is_active: boolean;
}

export const ROLE_LABELS: Record<UserRole, string> = {
  ADMIN: 'Administrator',
  CE: 'Chief Engineer',
  SE: 'Superintending Engineer',
  EE: 'Executive Engineer',
  AE: 'Assistant Engineer',
  JE: 'Junior Engineer',
  CONTRACTOR: 'Contractor',
  VIEWER: 'Viewer',
};

export function canApprove(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE', 'EE'].includes(role);
}

export function canCreateEstimate(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE', 'EE', 'AE'].includes(role);
}

export function canLockEstimate(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE'].includes(role);
}

export function canUploadSSR(role: UserRole): boolean {
  return ['ADMIN', 'CE', 'SE'].includes(role);
}

```

### File: `frontend/src/types/billing.ts`

```typescript
export interface MeasurementBook {
  id: number;
  work_order: number;
  project: number | null;
  mb_number: string;
  mb_date: string;
  period_from: string;
  period_to: string;
  location: string;
  total_measurements: number;
  total_quantity: number;
  total_amount: number;
  status: MBStatus;
  verified_by: number | null;
  approved_by: number | null;
  remarks: string;
  items: MBItem[];
  created_at: string;
}

export type MBStatus = 'draft' | 'submitted' | 'verified' | 'approved' | 'rejected';

export interface MBItem {
  id: number;
  measurement_book: number;
  work_order_item: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  previous_quantity: number;
  current_quantity: number;
  cumulative_quantity: number;
  amount: number;
  cumulative_amount: number;
  measurement_type: 'regular' | 'extra' | 'deviation' | 'revision';
  is_ssr_compliant: boolean;
  deviation_percentage: number | null;
  location: string;
}

export interface RABill {
  id: number;
  work_order: number;
  measurement_book: number;
  ra_bill_number: string;
  bill_date: string;
  bill_period: string;
  gross_amount: number;
  deductions: number;
  net_amount: number;
  security_deposit: number;
  income_tax: number;
  gst: number;
  labour_cess: number;
  other_deductions: number;
  paid_amount: number;
  payment_date: string | null;
  status: RABillStatus;
  items: RABillItem[];
  bill_deductions: Deduction[];
  created_at: string;
  period_from?: string;
  period_to?: string;
}

export interface WorkOrder {
  id: number;
  tender: number;
  bid: number;
  contractor: number;
  work_order_number: string;
  order_date: string;
  work_order_amount: number;
  security_deposit: number;
  completion_period: number;
  status: string;
  created_at: string;
}

export type RABillStatus =
  | 'draft'
  | 'submitted'
  | 'checked'
  | 'passed'
  | 'paid'
  | 'rejected';

export interface RABillItem {
  id: number;
  ra_bill: number;
  mb_item: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  amount: number;
  previous_cumulative_quantity: number;
  previous_cumulative_amount: number;
  current_cumulative_quantity: number;
  current_cumulative_amount: number;
  net_amount: number;
}

export interface Deduction {
  id: number;
  deduction_type: 'security' | 'tax' | 'gst' | 'cess' | 'retention' | 'advance' | 'other';
  description: string;
  amount: number;
  percentage: number | null;
  is_applied: boolean;
  is_recoverable: boolean;
}

```

### File: `frontend/src/types/estimate.ts`

```typescript
export interface ProjectEstimate {
  id: number;
  uuid: string;
  estimate_number: string;
  version: number;
  title: string;
  location: string;
  department: string;
  estimate_type: string;
  funding_source: string;
  scheme: string;
  total_amount: number;
  labour_cess: number;
  gst: number;
  contingency: number;
  royalty: number;
  other_charges: number;
  net_amount: number;
  status: EstimateStatus;
  status_display: string;
  is_locked: boolean;
  ssr_version: number;
  ssr_version_name: string;
  created_by_name: string | null;
  boq_items: BOQItem[];
  financial_policy: number | null;
  created_at: string;
  updated_at: string;
}

export type EstimateStatus =
  | 'draft'
  | 'submitted'
  | 'under_review'
  | 'approved'
  | 'locked'
  | 'rejected'
  | 'superseded';

export interface BOQItem {
  id: number;
  uuid: string;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  is_ssr_based: boolean;
  ssr_item: number | null;
  ssr_item_code: string | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  original_ssr_rate: number | null;
  is_rate_locked: boolean;
  remarks: string;
  metadata: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

export interface CreateEstimateRequest {
  title: string;
  location: string;
  department: string;
  estimate_type: string;
  funding_source: string;
  scheme: string;
  ssr_version: number;
}

export interface AddBOQItemRequest {
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  is_ssr_based: boolean;
  ssr_item?: number;
  remarks?: string;
}

export interface FinancialSummary {
  base_amount: number;
  labour_cess: number;
  gst: number;
  contingency: number;
  royalty: number;
  other_charges: number;
  net_amount: number;
}

```

### File: `frontend/src/types/estimator.ts`

```typescript
export interface ProjectEstimate {
  id: number;
  estimate_number: string;
  version: number;
  title: string;
  location: string;
  department: string;
  estimate_type: string;
  funding_source: string;
  scheme: string;
  total_amount: number;
  labour_cess: number;
  gst: number;
  contingency: number;
  royalty: number;
  other_charges: number;
  net_amount: number;
  status: string;
  status_display: string;
  prepared_by: number;
  checked_by?: number;
  approved_by?: number;
  remarks: string;
  revision_notes: string;
  ssr_version: number;
  ssr_version_name: string;
  boq_items: BOQItem[];
  quantity_calculations: any[];
  documents: any[];
  created_at: string;
  updated_at: string;
}

export interface BOQItem {
  id?: number;
  item_number: string;
  description: string;
  unit: string;
  rate: number;
  quantity: number;
  total_amount: number;
  labour_rate?: number;
  material_rate?: number;
  machinery_rate?: number;
  chapter?: string;
  subchapter?: string;
  category?: string;
  is_ssr_based: boolean;
  ssr_item?: number;
  remarks?: string;
  metadata?: any;
}

export interface SSRVersion {
  id: number;
  name: string;
  version_number: number;
  is_active: boolean;
  created_at: string;
}

```

### File: `frontend/src/types/ssr.ts`

```typescript
export interface SSRSourceFile {
  id: number;
  tenant: number;
  file_name: string;
  file_type: 'excel' | 'pdf';
  file_size: number;
  file_checksum: string;
  total_pages: number | null;
  has_ocr: boolean;
  ocr_confidence: number | null;
  upload_status: SSRUploadStatus;
  uploaded_by: number | null;
  uploaded_at: string;
  processed_at: string | null;
  metadata: Record<string, unknown>;
}

export type SSRUploadStatus = 'pending' | 'processing' | 'completed' | 'failed';

export interface SSRVersion {
  id: number;
  uuid: string;
  name: string;
  version_number: string;
  version_code: string;
  effective_from: string | null;
  effective_to: string | null;
  department: string;
  region: string;
  schedule_type: SSRScheduleType;
  status: SSRVersionStatus;
  is_latest: boolean;
  is_default: boolean;
  government_order_no: string;
  order_date: string | null;
  total_items: number;
  checksum: string;
  schema_version: string;
  uploaded_by: number | null;
  uploaded_by_name: string | null;
  approved_by: number | null;
  approved_by_name: string | null;
  created_at: string;
  updated_at: string;
  activated_at: string | null;
  archived_at: string | null;
}

export type SSRScheduleType =
  | 'ssr'
  | 'csr'
  | 'mjp'
  | 'departmental'
  | 'custom';

export type SSRVersionStatus =
  | 'draft'
  | 'under_review'
  | 'active'
  | 'archived'
  | 'superseded'
  | 'rejected';

export interface SSRItem {
  id: number;
  uuid: string;
  item_code: string;
  description: string;
  unit: string;
  rate: number | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  category: string;
  chapter: string;
  subchapter: string;
  metadata_json: Record<string, unknown>;
  is_validated: boolean;
  validation_errors: string[];
  created_at: string;
  updated_at: string;
}

export interface SSRSheet {
  id: number;
  sheet_name: string;
  sheet_index: number;
  max_row: number | null;
  max_column: number | null;
  has_merged_cells: boolean;
  title_rows: number[];
  header_rows: number[];
  data_rows: number[];
  footer_rows: number[];
  merged_cells: MergedCellRange[];
  metadata: Record<string, unknown>;
  created_at: string;
}

export interface MergedCellRange {
  range: string;
  min_row: number;
  max_row: number;
  min_col: number;
  max_col: number;
  value: string;
}

export interface LogEntry {
  timestamp: string;
  level: 'INFO' | 'WARNING' | 'ERROR' | 'SUCCESS';
  message: string;
}

export interface SSRIngestionTask {
  id: number;
  task_type: 'excel' | 'pdf' | 'promotion';
  status: 'pending' | 'processing' | 'completed' | 'failed';
  file_name: string;
  total_items: number;
  processed_items: number;
  valid_items: number;
  invalid_items: number;
  options: Record<string, unknown>;
  error_log: unknown[];
  logs: LogEntry[];
  result_summary: Record<string, unknown>;
  started_at: string | null;
  completed_at: string | null;
  created_at: string;
}

export interface SSRItemStaging {
  id: number;
  item_code: string;
  description: string;
  unit: string;
  rate: number | null;
  labour_rate: number | null;
  material_rate: number | null;
  machinery_rate: number | null;
  category: string;
  chapter: string;
  subchapter: string;
  raw_row_data: Record<string, unknown>;
  normalized_data: Record<string, unknown>;
  metadata_json: Record<string, unknown>;
  confidence: number;
  review_status: 'pending' | 'reviewed' | 'rejected' | 'promoted';
  validation_errors: string[];
  ai_corrections: Record<string, unknown>;
  source_file_name: string | null;
  sheet_name: string | null;
  page_number: number | null;
  created_at: string;
  updated_at: string;
}

export interface SSRUploadRequest {
  file: File;
  schedule_type: SSRScheduleType;
  department: string;
  region: string;
  version_number: string;
  effective_from: string;
  name: string;
}

export interface PromotionResult {
  promoted: number;
  skipped_duplicates: Array<{ item_code: string; staging_id: number; reason: string }>;
  conflict_items: Array<{ item_code: string; reason: string }>;
  validation_errors: Array<{ item_code: string; errors: unknown }>;
  errors: string[];
}

export interface ExplorerCellData {
  col: number;
  value: string | number | null;
  type: string;
  merged: boolean;
}

export interface ExplorerRowData {
  row_index: number;
  row_type: 'title' | 'header' | 'subheader' | 'data' | 'footer' | 'empty' | 'other';
  cells: ExplorerCellData[];
}

export interface ExplorerSheetData {
  sheet_name: string;
  sheet_index: number;
  total_rows: number;
  headers: Array<{ index: number; name: string; inferred_type: string }>;
  header_row_indices: number[];
  data_start_row: number;
  merged_cells: MergedCellRange[];
  row_types: Record<string, string>;
  rows: ExplorerRowData[];
}

export interface SSRMarkdownPage {
  id: number;
  page_number: number;
  markdown_content: string;
  text_content: string;
  layout_data: Record<string, unknown>;
  table_data: any[];
  page_image: string | null;
  ocr_confidence: number | null;
  has_table: boolean;
  is_continuation: boolean;
  created_at: string;
  updated_at: string;
}

export interface SSRTableBlock {
  id: number;
  table_index: number;
  start_row: number;
  end_row: number;
  start_col: number;
  end_col: number;
  headers: any[];
  column_definitions: any[];
  data_rows: any[];
  confidence: number;
  metadata: Record<string, unknown>;
  created_at: string;
}

export interface SSRExtractedTable {
  id: number;
  table_index: number;
  page_number: number;
  markdown_page?: number;
  title?: string;
  headers: string[];
  rows: Record<string, string | number | null>[];
  raw_markdown: string;
  row_count: number;
  column_count: number;
  confidence: number;
  detected_table_type?: string;
  metadata?: Record<string, unknown>;
  created_at: string;
}

export interface SSRFileDataset {
  id: number;
  source_file: number;
  source_file_name: string;
  name: string;
  description: string;
  status: 'draft' | 'processing' | 'ready' | 'failed' | 'archived';
  status_display: string;
  total_tables: number;
  total_groups: number;
  total_rows: number;
  schema_catalog: Record<string, {
    name: string;
    headers: string[];
    row_count: number;
  }>;
  ai_summary: Record<string, any>;
  metadata: Record<string, any>;
  created_by: number | null;
  created_at: string;
  updated_at: string;
}

export interface SSRTableGroup {
  id: number;
  dataset: number;
  group_key: string;
  display_name: string;
  detected_table_type: string;
  canonical_headers: string[];
  header_aliases: Record<string, string>;
  table_count: number;
  row_count: number;
  confidence: number;
  ai_reasoning: string;
  metadata: Record<string, any>;
  created_at: string;
}

export interface SSRNormalizedTableRow {
  id: number;
  dataset: number;
  table_group: number;
  page_number: number;
  table_index: number;
  row_index: number;
  row_data: Record<string, any>;
  raw_row_data: Record<string, any>;
  item_no: string;
  description: string;
  unit: string;
  rate: number | null;
  confidence: number;
  validation_errors: string[];
  created_at: string;
}

```

### File: `frontend/src/types/tender.ts`

```typescript
export interface Tender {
  id: number;
  tenant: number;
  estimate: number;
  tender_number: string;
  title: string;
  department: string;
  location: string;
  work_description: string;
  publish_date: string | null;
  bid_opening_date: string | null;
  bid_closing_date: string | null;
  completion_deadline: string | null;
  estimated_amount: number;
  earnest_money: number;
  security_deposit: number;
  bid_value: number | null;
  status: TenderStatus;
  is_ssr_based: boolean;
  terms_conditions: Record<string, unknown>;
  special_conditions: Record<string, unknown>;
  metadata: Record<string, unknown>;
  items: TenderItem[];
  created_at: string;
  updated_at: string;
  bids?: Bid[];
}

export type TenderStatus =
  | 'draft'
  | 'published'
  | 'bidding'
  | 'evaluation'
  | 'awarded'
  | 'cancelled';

export interface TenderItem {
  id: number;
  tender: number;
  boq_item: number;
  item_number: string;
  description: string;
  unit: string;
  estimated_quantity: number;
  estimated_rate: number;
  estimated_amount: number;
  ssr_item: number | null;
  ssr_rate: number | null;
  min_rate: number | null;
  max_rate: number | null;
}

export interface Contractor {
  id: number;
  contractor_code: string;
  name: string;
  type: string;
  registration_number: string;
  pan_number: string;
  gstin: string;
  class_category: string;
  work_category: string;
  financial_limit: number | null;
  performance_score: number;
  is_blacklisted: boolean;
}

export interface Bid {
  id: number;
  tender: number;
  contractor: number;
  bid_number: string;
  bid_amount: number;
  bid_date: string;
  status: BidStatus;
  evaluation_score: number | null;
  ranking: number | null;
  items: BidItem[];
  created_at: string;
  contractor_name?: string;
  contractor_id?: number;
}

export type BidStatus =
  | 'draft'
  | 'submitted'
  | 'under_evaluation'
  | 'qualified'
  | 'disqualified'
  | 'awarded'
  | 'rejected';

export interface BidItem {
  id: number;
  bid: number;
  tender_item: number;
  bid_rate: number;
  bid_quantity: number;
  bid_amount: number;
  is_compliant: boolean;
}

export interface WorkOrder {
  id: number;
  tender: number;
  bid: number;
  contractor: number;
  work_order_number: string;
  order_date: string;
  work_order_amount: number;
  security_deposit: number;
  completion_period: number;
  status: WorkOrderStatus;
  created_at: string;
}

export type WorkOrderStatus =
  | 'draft'
  | 'issued'
  | 'accepted'
  | 'commenced'
  | 'completed'
  | 'terminated';

export interface ComparativeStatement {
  id: number;
  tender: number;
  statement_number: string;
  prepared_date: string;
  l1_bid: number | null;
  l2_bid: number | null;
  l3_bid: number | null;
  amount_saving: number | null;
  percentage_saving: number | null;
  recommended_bid: number | null;
  recommendation_notes: string;
}

```

### File: `frontend/src/types/workflow.ts`

```typescript
export interface ApprovalWorkflow {
  id: number;
  name: string;
  workflow_type: string;
  department: string;
  project_type: string;
  is_active: boolean;
  approval_steps: ApprovalStepConfig[];
  created_at: string;
}

export interface ApprovalStepConfig {
  approver_role: string;
  auto_approve: boolean;
  timeout_days: number;
}

export interface ApprovalInstance {
  id: number;
  workflow: number;
  workflow_name: string;
  content_type: number;
  content_type_name: string;
  object_id: number;
  current_step: number;
  current_status: ApprovalStatus;
  current_approver: number | null;
  submitted_at: string;
  last_action_at: string;
  completed_at: string | null;
  remarks: string;
  steps: ApprovalStepDetail[];
}

export type ApprovalStatus =
  | 'pending'
  | 'approved'
  | 'rejected'
  | 'escalated'
  | 'returned';

export interface ApprovalStepDetail {
  id: number;
  step_number: number;
  approver_role: string;
  approver_user: number | null;
  approver_user_name: string | null;
  status: ApprovalStatus;
  decision_date: string | null;
  remarks: string;
}

export interface Notification {
  id: number;
  notification_type: 'approval' | 'reminder' | 'status' | 'comment' | 'escalation';
  title: string;
  message: string;
  is_read: boolean;
  priority: number;
  action_url: string;
  action_label: string;
  created_at: string;
}

```

### File: `frontend/src/vite-env.d.ts`

```typescript
/// <reference types="vite/client" />

```

### File: `frontend/tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": false,
    "noUnusedParameters": false,
    "noFallthroughCasesInSwitch": true,
    "baseUrl": ".",
    "paths": {
      "@/*": ["src/*"]
    },
    "types": ["vite/client"]
  },
  "include": ["src"],
  "exclude": ["src/legacy"],
  "references": [{ "path": "./tsconfig.node.json" }]
}

```

### File: `frontend/tsconfig.node.json`

```json
{
  "compilerOptions": {
    "composite": true,
    "skipLibCheck": true,
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true
  },
  "include": ["vite.config.ts"]
}

```

### File: `frontend/vite.config.d.ts`

```typescript
declare const _default: import("vite").UserConfig;
export default _default;

```

### File: `frontend/vite.config.js`

```javascript
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'path';
export default defineConfig({
    plugins: [react()],
    resolve: {
        alias: {
            '@': path.resolve(__dirname, './src'),
        },
    },
    server: {
        port: 3005,
        proxy: {
            '/api': {
                target: 'http://localhost:8000',
                changeOrigin: true,
            },
        },
    },
    build: {
        outDir: 'dist',
        sourcemap: false,
        rollupOptions: {
            output: {
                manualChunks: {
                    vendor: ['react', 'react-dom', 'react-router-dom'],
                    mui: ['@mui/material', '@mui/icons-material'],
                    query: ['@tanstack/react-query', '@tanstack/react-table'],
                },
            },
        },
    },
});

```

### File: `frontend/vite.config.ts`

```typescript
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 3005,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
  build: {
    outDir: 'dist',
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom', 'react-router-dom'],
          mui: ['@mui/material', '@mui/icons-material'],
          query: ['@tanstack/react-query', '@tanstack/react-table'],
        },
      },
    },
  },
});

```
