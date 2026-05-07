# backend/apps/analytics/api/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response

from apps.analytics.duckdb_engine import DuckDBAnalyticsEngine
from apps.tender.models import Tender
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion


class AnalyticsDashboardView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tenant = self.get_tenant()

        data = {
            "tenants": tenant.id,
            "tenders": Tender.objects.filter(tenant=tenant).count(),
            "estimates": ProjectEstimate.objects.filter(tenant=tenant).count(),
            "active_ssr_versions": SSRVersion.objects.filter(
                tenant=tenant, status="active"
            ).count(),
        }
        return success_response(data)


class BudgetVsActualView(TenantScopedViewSetMixin, APIView):
    """Consolidated from analytics/api.py — DuckDB-powered analytics."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tenant = self.get_tenant()

        engine = DuckDBAnalyticsEngine(tenant.id)
        data = engine.get_budget_vs_actual()
        return success_response(data)


class RateTrendView(TenantScopedViewSetMixin, APIView):
    """Consolidated from analytics/api.py — DuckDB-powered rate trends."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tenant = self.get_tenant()

        category = request.query_params.get("category")
        engine = DuckDBAnalyticsEngine(tenant.id)
        data = engine.get_rate_trends(category=category)
        return success_response(data)
