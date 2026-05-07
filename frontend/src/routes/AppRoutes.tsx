import React, { Suspense, lazy } from 'react';
import { Routes, Route, Navigate, useSearchParams } from 'react-router-dom';
import { Box } from '@mui/material';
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
const AIMarkdownDatasetBuilder = lazy(() => import('../pages/ssr/AIMarkdownDatasetBuilder'));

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

const AIMarkdownDatasetRoute = () => {
  const [searchParams] = useSearchParams();
  const sourceFileId = Number(searchParams.get('sourceFile'));
  if (!sourceFileId) return <Box sx={{ p: 4 }}>Missing sourceFile query parameter.</Box>;
  return <AIMarkdownDatasetBuilder sourceFileId={sourceFileId} />;
};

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
        <Route path="/ssr/ai-markdown-dataset" element={<AIMarkdownDatasetRoute />} />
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
