# API Code Index

Generated: 2026-05-06 19:36:01
Project root: `/home/abhay/ZAI/Z3.1`
Files indexed: `36`

---

## File List

- `backend/apps/ai_agent/api/urls.py`
- `backend/apps/ai_agent/api/views.py`
- `backend/apps/ai_agent/views.py`
- `backend/apps/analytics/api/__init__.py`
- `backend/apps/analytics/api/urls.py`
- `backend/apps/analytics/api/views.py`
- `backend/apps/analytics/urls.py`
- `backend/apps/billing/api/urls.py`
- `backend/apps/billing/api/views.py`
- `backend/apps/core/api/decorators.py`
- `backend/apps/core/api/mixins.py`
- `backend/apps/core/api/permissions.py`
- `backend/apps/core/api/responses.py`
- `backend/apps/core/api/urls.py`
- `backend/apps/core/api/views.py`
- `backend/apps/documents/api/__init__.py`
- `backend/apps/documents/api/serializers.py`
- `backend/apps/documents/api/views.py`
- `backend/apps/documents/urls.py`
- `backend/apps/estimator/api/urls.py`
- `backend/apps/estimator/api/views.py`
- `backend/apps/integration/api/views.py`
- `backend/apps/ssr/api/__init__.py`
- `backend/apps/ssr/api/explorer_views.py`
- `backend/apps/ssr/api/urls.py`
- `backend/apps/ssr/api/version_views.py`
- `backend/apps/ssr/api/views.py`
- `backend/apps/tender/api/urls.py`
- `backend/apps/tender/api/views.py`
- `backend/apps/tender/views.py`
- `backend/apps/vision/urls.py`
- `backend/apps/workflow/api/urls.py`
- `backend/apps/workflow/api/views.py`
- `backend/apps/workflow/views.py`
- `backend/config/middleware.py`
- `backend/config/urls.py`

---

## Source Code

### File: `backend/apps/ai_agent/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AIConversationViewSet, AIMessageViewSet,
    SSRQueryViewSet
)

router = DefaultRouter()
router.register(r'conversations', AIConversationViewSet, basename='ai-conversation')
router.register(r'ssr-queries', SSRQueryViewSet, basename='ssr-query')

urlpatterns = [
    path('', include(router.urls)),
    path('conversations/<int:conversation_pk>/messages/', AIMessageViewSet.as_view({
        'get': 'list'
    }), name='ai-message-list'),
    path('conversations/<int:conversation_pk>/messages/<int:pk>/', AIMessageViewSet.as_view({
        'get': 'retrieve'
    }), name='ai-message-detail'),
]

```

### File: `backend/apps/ai_agent/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ai_agent.models import AIConversation, AIMessage, AIKnowledgeBase
from apps.ai_agent.serializers import (
    AIConversationSerializer,
    AIMessageSerializer,
    AIKnowledgeBaseSerializer,
)
from apps.ai_agent.services.ai_service import AIService, SSRQueryService


class AIConversationViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = AIConversation.objects.all()
    serializer_class = AIConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return AIConversation.objects.filter(
            tenant=self.get_tenant(),
            user=self.request.user,
        ).order_by("-last_activity")

    @action(detail=True, methods=["post"])
    def send_message(self, request, pk=None):
        conversation = self.get_object()
        message_content = request.data.get("message", "")

        ai_service = AIService()
        try:
            ai_message = ai_service.send_message(
                conversation, message_content, request.user
            )
            return success_response(AIMessageSerializer(ai_message).data)
        except Exception as e:
            return error_response(str(e))

    @action(detail=False, methods=["post"])
    def new_conversation(self, request):
        conversation_type = request.data.get("type", "general")
        title = request.data.get("title", "New Conversation")

        ai_service = AIService()
        conversation = ai_service.create_conversation(
            self.get_tenant(), request.user, conversation_type, title
        )

        return success_response(
            AIConversationSerializer(conversation).data,
            status_code=status.HTTP_201_CREATED,
        )


class AIMessageViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = AIMessage.objects.all()
    serializer_class = AIMessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return AIMessage.objects.filter(
            tenant=self.get_tenant(),
            conversation_id=self.kwargs["conversation_pk"],
            conversation__user=self.request.user,
        ).order_by("created_at")


class SSRQueryViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["post"])
    def find_items(self, request):
        query = request.data.get("query", "")
        filters = request.data.get("filters", {})

        ai_service = AIService()
        ssr_service = SSRQueryService(ai_service)

        try:
            items = ssr_service.find_ssr_items(self.get_tenant(), query, filters)
            from apps.ssr.serializers import SSRItemSerializer

            return success_response(
                SSRItemSerializer(items, many=True).data,
                message=f"Found {items.count()} items",
            )
        except Exception as e:
            return error_response(str(e))

```

### File: `backend/apps/ai_agent/views.py`

```python
from django.shortcuts import render

# Create your views here.

```

### File: `backend/apps/analytics/api/__init__.py`

```python

```

### File: `backend/apps/analytics/api/urls.py`

```python
# backend/apps/analytics/api/urls.py
from django.urls import path
from .views import (
    AnalyticsDashboardView,
    BudgetVsActualView,
    RateTrendView,
)

urlpatterns = [
    path("dashboard/", AnalyticsDashboardView.as_view(), name="analytics-dashboard"),
    path("budget-vs-actual/", BudgetVsActualView.as_view(), name="analytics-budget-vs-actual"),
    path("rate-trends/", RateTrendView.as_view(), name="analytics-rate-trends"),
]

```

### File: `backend/apps/analytics/api/views.py`

```python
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

```

### File: `backend/apps/analytics/urls.py`

```python
# backend/apps/analytics/urls.py
from django.urls import path, include

urlpatterns = [
    path("", include("apps.analytics.api.urls")),
]

```

### File: `backend/apps/billing/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MeasurementBookViewSet, MBItemViewSet,
    RABillViewSet, RABillItemViewSet, DeductionViewSet
)

router = DefaultRouter()
router.register(r'measurement-books', MeasurementBookViewSet, basename='mb')
router.register(r'ra-bills', RABillViewSet, basename='ra-bill')
router.register(r'deductions', DeductionViewSet, basename='deduction')

urlpatterns = [
    path('', include(router.urls)),
    # Explicit nested routes to capture mb_pk and ra_bill_pk correctly
    path('measurement-books/<int:mb_pk>/items/', MBItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='mb-item-list'),
    path('measurement-books/<int:mb_pk>/items/<int:pk>/', MBItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='mb-item-detail'),
    
    path('ra-bills/<int:ra_bill_pk>/items/', RABillItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='ra-bill-item-list'),
    path('ra-bills/<int:ra_bill_pk>/items/<int:pk>/', RABillItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='ra-bill-item-detail'),
]

```

### File: `backend/apps/billing/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.billing.models import (
    MeasurementBook,
    MBItem,
    RABill,
    RABillItem,
    Deduction,
)
from apps.billing.serializers import (
    MeasurementBookSerializer,
    MBItemSerializer,
    RABillSerializer,
    RABillItemSerializer,
    DeductionSerializer,
)
from apps.billing.services.billing_service import BillingService
from apps.tender.models import WorkOrder


class MeasurementBookViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = MeasurementBook.objects.all()
    serializer_class = MeasurementBookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MeasurementBook.objects.filter(
            tenant=self.get_tenant()
        ).select_related("work_order")

    @action(detail=False, methods=["post"])
    def create_from_workorder(self, request):
        work_order_id = request.data.get("work_order_id")
        try:
            work_order = WorkOrder.objects.get(
                pk=work_order_id, tenant=self.get_tenant()
            )
        except WorkOrder.DoesNotExist:
            return error_response("Work order not found", status_code=404)

        service = BillingService()
        try:
            mb = service.create_measurement_book(
                work_order,
                request.data.get("period_from"),
                request.data.get("period_to"),
                request.user,
                request.data.get("items", []),
            )
            return success_response(
                MeasurementBookSerializer(mb).data,
                message="Measurement book created",
            )
        except Exception as e:
            return error_response(str(e))


class MBItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = MBItem.objects.all()
    serializer_class = MBItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MBItem.objects.filter(
            tenant=self.get_tenant(),
            measurement_book_id=self.kwargs["mb_pk"],
        )


class RABillViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = RABill.objects.all()
    serializer_class = RABillSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RABill.objects.filter(tenant=self.get_tenant())

    @action(detail=False, methods=["post"])
    def create_from_mb(self, request):
        mb_id = request.data.get("mb_id")
        try:
            mb = MeasurementBook.objects.get(
                pk=mb_id, tenant=self.get_tenant()
            )
        except MeasurementBook.DoesNotExist:
            return error_response("Measurement book not found", status_code=404)

        service = BillingService()
        try:
            ra_bill = service.create_ra_bill(
                mb, request.user, request.data.get("deductions", {})
            )
            return success_response(RABillSerializer(ra_bill).data)
        except Exception as e:
            return error_response(str(e))


class RABillItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = RABillItem.objects.all()
    serializer_class = RABillItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return RABillItem.objects.filter(
            tenant=self.get_tenant(),
            ra_bill_id=self.kwargs["ra_bill_pk"],
        )


class DeductionViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = Deduction.objects.all()
    serializer_class = DeductionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Deduction.objects.filter(tenant=self.get_tenant())

```

### File: `backend/apps/core/api/decorators.py`

```python
from functools import wraps
import logging
from django.conf import settings
from rest_framework.response import Response
from rest_framework import status
from apps.core.api.responses import error_response

logger = logging.getLogger(__name__)

def safe_action(description="Action"):
    \"\"\"
    Decorator for DRF viewset actions to provide consistent error handling.
    In DEBUG mode, re-raises exceptions for development.
    In PRODUCTION, catches all exceptions and returns a 500 error response.
    \"\"\"
    def decorator(func):
        @wraps(func)
        def wrapper(self, request, *args, **kwargs):
            try:
                return func(self, request, *args, **kwargs)
            except Exception as exc:
                logger.exception(f"Error in {description}: {str(exc)}")
                
                if settings.DEBUG:
                    # In development, let it crash so we see the traceback
                    raise
                
                # In production, return a clean error response
                return error_response(
                    f"An unexpected error occurred during {description.lower()}.",
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        return wrapper
    return decorator

```

### File: `backend/apps/core/api/mixins.py`

```python
"""
apps/core/api/mixins.py

Every ViewSet inherits from TenantScopedViewSetMixin.
SECURITY: If tenant cannot be resolved, returns qs.none()
(empty queryset) instead of the full unfiltered table.
"""

from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied


class TenantScopedViewSetMixin:
    """
    Enforces tenant isolation on all CRUD operations.

    SECURITY GUARANTEES:
    - get_queryset() returns qs.none() if tenant is missing
    - perform_create() injects tenant
    - perform_update() validates tenant ownership
    - perform_destroy() validates tenant ownership
    """

    def get_tenant(self):
        """Resolve tenant from request. Raises PermissionDenied if missing."""
        tenant = getattr(self.request, "tenant", None)

        # Fallback: try user's tenant
        if tenant is None:
            if (
                hasattr(self.request, "user")
                and self.request.user.is_authenticated
            ):
                tenant = getattr(self.request.user, "tenant", None)

        if tenant is None:
            raise PermissionDenied(
                "Tenant could not be resolved. "
                "Ensure you are authenticated and belong to an organization."
            )

        return tenant

    def get_queryset(self):
        qs = super().get_queryset()

        try:
            tenant = self.get_tenant()
        except PermissionDenied:
            # SECURITY: Return EMPTY queryset — NEVER return unfiltered data
            return qs.none()

        # Filter by tenant FK
        if hasattr(qs.model, "tenant_id"):
            return qs.filter(tenant=tenant)
        if hasattr(qs.model, "tenant"):
            return qs.filter(tenant=tenant)

        # Model has no tenant field — return as-is
        return qs

    def perform_create(self, serializer):
        tenant = self.get_tenant()
        kwargs = {}
        model = serializer.Meta.model
        if hasattr(model, "tenant_id") or hasattr(model, "tenant"):
            kwargs["tenant"] = tenant
        serializer.save(**kwargs)

    def perform_update(self, serializer):
        tenant = self.get_tenant()
        instance = serializer.instance

        if hasattr(instance, "tenant_id") and instance.tenant_id != tenant.id:
            raise PermissionDenied(
                "Cannot modify resources from another tenant"
            )
        if (
            hasattr(instance, "tenant")
            and not hasattr(instance, "tenant_id")
            and instance.tenant != tenant
        ):
            raise PermissionDenied(
                "Cannot modify resources from another tenant"
            )

        super().perform_update(serializer)

    def perform_destroy(self, instance):
        tenant = self.get_tenant()

        if hasattr(instance, "tenant_id") and instance.tenant_id != tenant.id:
            raise PermissionDenied(
                "Cannot delete resources from another tenant"
            )
        if (
            hasattr(instance, "tenant")
            and not hasattr(instance, "tenant_id")
            and instance.tenant != tenant
        ):
            raise PermissionDenied(
                "Cannot delete resources from another tenant"
            )

        super().perform_destroy(instance)

```

### File: `backend/apps/core/api/permissions.py`

```python
from rest_framework.permissions import BasePermission


class IsTenantMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        obj_tenant = getattr(obj, "tenant", None)
        user_tenant = getattr(request.user, "tenant", None)
        if obj_tenant is None or user_tenant is None:
            return True
        return obj_tenant.id == user_tenant.id


class IsAdminOrCE(BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "role", "") in ("ADMIN", "CE") or request.user.is_superuser


class CanApprove(BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "can_approve", False) or request.user.is_superuser


class CanLockEstimate(BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "can_lock_estimate", False) or request.user.is_superuser

```

### File: `backend/apps/core/api/responses.py`

```python
from rest_framework.response import Response
from rest_framework import status


def success_response(data=None, message="", status_code=status.HTTP_200_OK):
    return Response(
        {"success": True, "data": data, "message": message},
        status=status_code,
    )


def error_response(error, detail=None, status_code=status.HTTP_400_BAD_REQUEST):
    return Response(
        {"success": False, "error": error, "detail": detail or {}},
        status=status_code,
    )


def paginated_response(data, total_count, message=""):
    return Response(
        {"success": True, "data": data, "count": total_count, "message": message},
    )

```

### File: `backend/apps/core/api/urls.py`

```python
from django.urls import path
from .views import HealthCheckView, AuditLogView, UserProfileView

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health-check"),
    path("audit/", AuditLogView.as_view(), name="audit-log"),
    path("me/", UserProfileView.as_view(), name="user-profile"),
]

```

### File: `backend/apps/core/api/views.py`

```python
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import connection
from django.conf import settings
from django.utils.decorators import method_decorator
import logging

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response

logger = logging.getLogger(__name__)


class HealthCheckView(APIView):
    """
    Health check endpoint for Docker and monitoring.

    CRITICAL: This must be AllowAny so Docker healthcheck
    can reach it without authentication. Global DRF default
    is IsAuthenticated, so we override explicitly.

    FIX: Also exempt from SSL redirect so Docker healthchecks
    work even when SECURE_SSL_REDIRECT=True.
    """

    permission_classes = [AllowAny]
    authentication_classes = []  # Skip auth entirely for speed

    def get(self, request):
        checks = {
            "database": self._check_database(),
            "redis": self._check_redis(),
            "storage": self._check_storage(),
            "overall_status": "healthy",
        }

        if any(
            v.get("status") == "unhealthy"
            for v in checks.values()
            if isinstance(v, dict)
        ):
            checks["overall_status"] = "unhealthy"

        code = status.HTTP_200_OK if checks["overall_status"] == "healthy" else 503
        return Response(checks, status=code)

    def _check_database(self):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            return {"status": "healthy"}
        except Exception as e:
            logger.error("DB health check failed: %s", e)
            return {"status": "unhealthy", "error": str(e)}

    def _check_redis(self):
        try:
            import redis

            r = redis.from_url(
                settings.CELERY_BROKER_URL, socket_connect_timeout=3
            )
            r.ping()
            return {"status": "healthy"}
        except Exception as e:
            logger.error("Redis health check failed: %s", e)
            return {"status": "unhealthy", "error": str(e)}

    def _check_storage(self):
        return {"status": "healthy"}
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from apps.core.models import AuditLog

class AuditLogView(TenantScopedViewSetMixin, APIView):
    """
    Read-only audit log endpoint for compliance.
    Only accessible by ADMIN and CE roles.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Role check using getattr for safety
        user_role = getattr(request.user, "role", "")
        if not (request.user.is_superuser or user_role in ("ADMIN", "CE")):
            raise PermissionDenied("Audit logs require ADMIN or CE role")

        tenant = self.get_tenant()

        # Build queryset
        qs = AuditLog.objects.filter(tenant=tenant).select_related("user")

        # Filters
        action = request.GET.get("action")
        if action:
            qs = qs.filter(action=action)

        content_type = request.GET.get("content_type")
        if content_type:
            qs = qs.filter(content_type__model=content_type)

        object_id = request.GET.get("object_id")
        if object_id:
            qs = qs.filter(object_id=object_id)

        user_id = request.GET.get("user_id")
        if user_id:
            qs = qs.filter(user_id=user_id)

        # Date range
        from_date = request.GET.get("from")
        to_date = request.GET.get("to")
        if from_date:
            qs = qs.filter(created_at__date__gte=from_date)
        if to_date:
            qs = qs.filter(created_at__date__lte=to_date)

        # Pagination
        limit = min(int(request.GET.get("limit", 100)), 500)
        offset = int(request.GET.get("offset", 0))
        total = qs.count()
        entries = qs.order_by("-created_at")[offset:offset + limit]

        data = []
        for entry in entries:
            data.append({
                "id": entry.id,
                "action": entry.action,
                "action_details": entry.action_details,
                "content_type": entry.content_type.model,
                "object_id": entry.object_id,
                "object_repr": entry.object_repr,
                "user": entry.user.username if entry.user else None,
                "changes": entry.changes,
                "ip_address": entry.ip_address,
                "created_at": entry.created_at.isoformat(),
            })

        return success_response(
            data=data,
            message=f"Retrieved {len(data)} audit log entries"
        )


class UserProfileView(TenantScopedViewSetMixin, APIView):
    """
    Returns the current user profile with role and tenant information.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        tenant = self.get_tenant()

        data = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "role": getattr(user, "role", "USER"),
            "tenant": {
                "id": tenant.id,
                "name": tenant.name,
                "schema_name": tenant.schema_name,
                "subdomain": getattr(tenant, "subdomain", tenant.schema_name),
            } if tenant else None,
            "permissions": list(user.get_all_permissions()),
        }

        return success_response(data)

```

### File: `backend/apps/documents/api/__init__.py`

```python

```

### File: `backend/apps/documents/api/serializers.py`

```python
# backend/apps/documents/api/serializers.py
from rest_framework import serializers
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)

class PDFSourceDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFSourceDocument
        fields = ["id", "file_name", "status", "page_count", "error_message", "created_at"]

class PDFExtractedPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedPage
        fields = ["id", "page_number", "raw_text", "ocr_used", "confidence"]

class PDFExtractedTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = PDFExtractedTable
        fields = ["id", "table_index", "flattened_headers", "inferred_schema", "confidence"]

class DynamicTableSchemaSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicTableSchema
        fields = ["id", "schema_name", "column_definitions", "confidence"]

class DynamicCanonicalTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalTable
        fields = ["id", "name", "table_type", "canonical_schema", "confidence"]

class DynamicCanonicalRowSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicCanonicalRow
        fields = [
            "id", 
            "source_page_number", 
            "source_table_index", 
            "source_row_index",
            "raw_row", 
            "normalized_row", 
            "promoted_fields", 
            "confidence"
        ]

```

### File: `backend/apps/documents/api/views.py`

```python
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.documents.models import (
    PDFSourceDocument,
    PDFExtractedPage,
    PDFExtractedTable,
    DynamicTableSchema,
    DynamicCanonicalTable,
    DynamicCanonicalRow
)
from apps.documents.api.serializers import (
    PDFSourceDocumentSerializer,
    PDFExtractedPageSerializer,
    PDFExtractedTableSerializer,
    DynamicTableSchemaSerializer,
    DynamicCanonicalTableSerializer,
    DynamicCanonicalRowSerializer
)
from apps.documents.tasks import process_pdf_document

class PDFDocumentViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = PDFSourceDocument.objects.all()
    serializer_class = PDFSourceDocumentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PDFSourceDocument.objects.filter(
            tenant=self.get_tenant()
        ).order_by("-created_at")

    def create(self, request, *args, **kwargs):
        file_obj = request.FILES.get("file")
        if not file_obj:
            return error_response("No file provided", status_code=status.HTTP_400_BAD_REQUEST)

        doc = PDFSourceDocument.objects.create(
            tenant=self.get_tenant(),
            original_file=file_obj,
            file_name=file_obj.name,
            status="pending",
            uploaded_by=request.user
        )
        
        process_pdf_document.delay(str(doc.id))
        
        serializer = self.get_serializer(doc)
        return success_response(
            serializer.data,
            message="PDF processing started",
            status_code=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["get"])
    def status(self, request, pk=None):
        doc = self.get_object()
        return success_response({"status": doc.status, "error": doc.error_message})

    @action(detail=True, methods=["get"])
    def pages(self, request, pk=None):
        doc = self.get_object()
        pages = doc.pages.all()
        serializer = PDFExtractedPageSerializer(pages, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def tables(self, request, pk=None):
        doc = self.get_object()
        tables = doc.tables.all()
        serializer = PDFExtractedTableSerializer(tables, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def schemas(self, request, pk=None):
        doc = self.get_object()
        schemas = doc.schemas.all()
        serializer = DynamicTableSchemaSerializer(schemas, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["get"])
    def canonical_tables(self, request, pk=None):
        doc = self.get_object()
        tables = doc.canonical_tables.all()
        serializer = DynamicCanonicalTableSerializer(tables, many=True)
        return success_response(serializer.data)

class DynamicCanonicalRowViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = DynamicCanonicalRowSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["canonical_table", "header_group", "source_page_number"]

    def get_queryset(self):
        return DynamicCanonicalRow.objects.filter(
            tenant=self.get_tenant()
        ).order_by("source_page_number", "source_table_index", "source_row_index")

```

### File: `backend/apps/documents/urls.py`

```python
# backend/apps/documents/urls.py
from rest_framework.routers import DefaultRouter
from apps.documents.api.views import PDFDocumentViewSet, DynamicCanonicalRowViewSet

router = DefaultRouter()
router.register(r"documents/pdf", PDFDocumentViewSet, basename="pdf-document")
router.register(r"canonical-rows", DynamicCanonicalRowViewSet, basename="canonical-row")

urlpatterns = router.urls

```

### File: `backend/apps/estimator/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProjectEstimateViewSet, BOQItemViewSet,
    SSRItemSearchViewSet
)

router = DefaultRouter()
router.register(r'estimates', ProjectEstimateViewSet)
router.register(r'ssr-search', SSRItemSearchViewSet, basename='ssr-search')

urlpatterns = [
    path('', include(router.urls)),
    path('estimates/<int:estimate_pk>/boq-items/', BOQItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='boq-item-list'),
    path('estimates/<int:estimate_pk>/boq-items/<int:pk>/', BOQItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='boq-item-detail'),
]

```

### File: `backend/apps/estimator/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from decimal import Decimal
from django.core.exceptions import ValidationError

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import SSRItem, SSRVersion
from apps.estimator.models import ProjectEstimate, BOQItem, RevisionRequest
from apps.estimator.serializers import (
    ProjectEstimateSerializer,
    BOQItemSerializer,
)


class ProjectEstimateViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ProjectEstimate.objects.all()
    serializer_class = ProjectEstimateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ProjectEstimate.objects.filter(
            tenant=self.get_tenant()
        ).select_related("ssr_version")

    def create(self, request, *args, **kwargs):
        ssr_id = request.data.get("ssr_version")
        if not ssr_id:
            return error_response("SSR version is mandatory for estimate creation")

        try:
            ssr = SSRVersion.objects.get(
                pk=ssr_id, tenant=self.get_tenant(), status="active"
            )
        except SSRVersion.DoesNotExist:
            return error_response("Invalid or inactive SSR version")

        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        est = self.get_object()
        if est.is_locked:
            return error_response(
                "Locked estimates cannot be edited. Create a revision instead.",
                status_code=423,
            )
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        est = self.get_object()
        if est.is_locked:
            return error_response(
                "Cannot delete locked estimate",
                status_code=423,
            )
        return super().destroy(request, *args, **kwargs)

    @action(detail=True, methods=["post"])
    def lock(self, request, pk=None):
        est = self.get_object()
        if est.status != "approved":
            if est.is_locked:
                return success_response(message="Estimate is already locked")
            return error_response("Only approved estimates can be locked")

        authority = request.data.get("authority", "")
        reason = request.data.get("reason", "")

        try:
            result = est.lock_estimate(request.user, authority, reason)
            ser = self.get_serializer(est)
            return success_response(ser.data, message="Estimate locked and immutable")
        except Exception as e:
            return error_response(str(e))

    @action(detail=True, methods=["post"])
    def request_revision(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Only locked estimates may be revised")

        new_ssr_id = request.data.get("new_ssr_version_id")
        reason = request.data.get("reason", "")
        new_ssr = None
        if new_ssr_id:
            try:
                new_ssr = SSRVersion.objects.get(
                    pk=new_ssr_id, tenant=self.get_tenant()
                )
            except SSRVersion.DoesNotExist:
                return error_response("Invalid SSR version supplied")

        rev = RevisionRequest.objects.create(
            tenant=self.get_tenant(),
            estimate=est,
            requested_by=request.user,
            reason=reason,
            proposed_ssr_version=new_ssr,
            status="pending",
        )
        return success_response(
            {"revision_request_id": rev.id},
            message="Revision request created, awaiting approval",
        )

    @action(detail=True, methods=["post"])
    def create_revision(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Only locked estimates can be revised")

        new_ssr_id = request.data.get("new_ssr_version_id")
        new_ssr = None
        if new_ssr_id:
            try:
                new_ssr = SSRVersion.objects.get(
                    pk=new_ssr_id, tenant=self.get_tenant()
                )
            except SSRVersion.DoesNotExist:
                return error_response("Invalid SSR version supplied")

        try:
            new_est = est.create_revision(new_ssr_version=new_ssr)
            ser = self.get_serializer(new_est)
            return success_response(ser.data, message="New revision created")
        except ValidationError as e:
            return error_response(str(e))

    @action(detail=True, methods=["get"])
    def ssr_snapshot(self, request, pk=None):
        est = self.get_object()
        if not est.is_locked:
            return error_response("Estimate not locked; no snapshot available")
        return success_response(est.ssr_snapshot)

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        est = self.get_object()
        est.status = "submitted"
        est.save(update_fields=["status"])
        return success_response(self.get_serializer(est).data, message="Estimate submitted")

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        est = self.get_object()
        est.status = "approved"
        est.save(update_fields=["status"])
        return success_response(self.get_serializer(est).data, message="Estimate approved")

    @action(detail=True, methods=["post"])
    def revise(self, request, pk=None):
        """Action for handling revision status transitions."""
        est = self.get_object()
        est.status = "draft"
        est.is_locked = False
        est.save(update_fields=["status", "is_locked"])
        return success_response(self.get_serializer(est).data, message="Estimate moved to draft for revision")


class BOQItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = BOQItem.objects.all()
    serializer_class = BOQItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BOQItem.objects.filter(
            tenant=self.get_tenant(),
            estimate_id=self.kwargs["estimate_pk"],
        )

    def perform_create(self, serializer):
        serializer.save(
            tenant=self.get_tenant(),
            estimate_id=self.kwargs["estimate_pk"],
        )


class SSRItemSearchViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        query = request.GET.get("query", "")
        department = request.GET.get("department")

        tenant = self.get_tenant()
        queryset = SSRItem.objects.filter(
            tenant=tenant,
            version__status="active",
        )

        if query:
            from django.db.models import Q

            queryset = queryset.filter(
                Q(item_code__icontains=query)
                | Q(description__icontains=query)
            )

        if department:
            queryset = queryset.filter(version__department=department)

        from apps.ssr.serializers import SSRItemSerializer

        total = queryset.count()
        items = queryset[:50]

        return success_response({
            "count": total,
            "limit": 50,
            "results": SSRItemSerializer(items, many=True).data,
        })

```

### File: `backend/apps/integration/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.core.exceptions import PermissionDenied
from django.utils import timezone

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.integration.models import TenderExport, GovernmentSubmission

class TenderingIntegrationViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """Integration hooks for tendering systems"""
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def export_to_tender(self, request, pk=None):
        """Export locked estimate to tendering system"""
        from apps.estimator.models import ProjectEstimate
        
        tenant = self.get_tenant()
        try:
            estimate = ProjectEstimate.objects.get(pk=pk, tenant=tenant)
        except ProjectEstimate.DoesNotExist:
             return error_response('Estimate not found', status_code=status.HTTP_404_NOT_FOUND)
             
        if not estimate.is_locked:
            return error_response('Only locked estimates can be exported to tender', status_code=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Generate tender export data
            export_data = self._generate_tender_export(estimate)
            
            # Create export record
            export_record = TenderExport.objects.create(
                tenant=tenant,
                estimate=estimate,
                export_data=export_data,
                exported_by=request.user,
                status='pending'
            )
            
            return success_response({
                'export_id': export_record.id,
                'estimate_number': estimate.estimate_number,
                'ssr_version': estimate.ssr_version.version_number
            }, message='Estimate exported to tender system successfully')
            
        except Exception as e:
            return error_response(str(e))
    
    def _generate_tender_export(self, estimate):
        """Generate tender export data with frozen rates"""
        export_data = {
            'metadata': {
                'export_timestamp': timezone.now().isoformat(),
                'estimate_number': estimate.estimate_number,
                'estimate_version': estimate.version,
                'ssr_version': estimate.ssr_version.version_number,
                'ssr_name': estimate.ssr_version.name,
                'department': estimate.ssr_version.department,
                'total_amount': float(estimate.net_amount) if estimate.net_amount else 0,
                'currency': 'INR',
                'rate_basis': 'frozen_ssr_rates'
            },
            'boq_items': [],
            'terms_and_conditions': {
                'rate_lock_clause': 'Rates are frozen as per SSR version {} effective from {}'.format(
                    estimate.ssr_version.version_number,
                    estimate.ssr_version.effective_from.isoformat()
                ),
                'validity_period': '90 days',
                'escalation_clause': 'No price escalation applicable'
            }
        }
        
        # Add BOQ items with frozen rates
        for boq_item in estimate.boq_items.all():
            item_data = {
                'item_number': boq_item.item_number,
                'description': boq_item.description,
                'unit': boq_item.unit,
                'rate': float(boq_item.rate) if boq_item.rate else None,
                'quantity': float(boq_item.quantity) if boq_item.quantity else None,
                'amount': float(boq_item.total_amount) if boq_item.total_amount else None,
                'is_ssr_based': boq_item.is_ssr_based,
                'ssr_reference': {
                    'item_code': boq_item.ssr_item.item_code if boq_item.ssr_item else None,
                    'version': estimate.ssr_version.version_number
                } if boq_item.is_ssr_based else None
            }
            export_data['boq_items'].append(item_data)
        
        return export_data

class GovernmentPortalIntegrationViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """Integration hooks for government portals"""
    permission_classes = [IsAuthenticated]
    
    @action(detail=True, methods=['post'])
    def submit_for_approval(self, request, pk=None):
        """Submit estimate to government approval portal"""
        from apps.estimator.models import ProjectEstimate
        
        tenant = self.get_tenant()
        try:
            estimate = ProjectEstimate.objects.get(pk=pk, tenant=tenant)
        except ProjectEstimate.DoesNotExist:
             return error_response('Estimate not found', status_code=status.HTTP_404_NOT_FOUND)
             
        if not estimate.is_locked:
            return error_response('Only locked estimates can be submitted for government approval', status_code=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Generate government submission package
            submission_package = self._generate_submission_package(estimate)
            
            # Create submission record
            submission = GovernmentSubmission.objects.create(
                tenant=tenant,
                estimate=estimate,
                submission_data=submission_package,
                submitted_by=request.user,
                portal_reference=request.data.get('portal_reference'),
                status='submitted'
            )
            
            return success_response({
                'submission_id': submission.id,
                'portal_reference': submission.portal_reference,
                'estimate_number': estimate.estimate_number
            }, message='Estimate submitted to government portal successfully')
            
        except Exception as e:
            return error_response(str(e))
    
    def _generate_submission_package(self, estimate):
        """Generate government submission package"""
        package = {
            'header': {
                'submission_date': timezone.now().isoformat(),
                'estimate_reference': estimate.estimate_number,
                'department': estimate.ssr_version.department,
                'schedule_type': estimate.ssr_version.schedule_type,
                'ssr_version': estimate.ssr_version.version_number,
                'government_order_reference': estimate.ssr_version.government_order_no,
                'total_sanction_amount': float(estimate.net_amount) if estimate.net_amount else 0
            },
            'compliance_section': {
                'ssr_compliance': True,
                'rate_lock_verified': True,
                'audit_trail_available': True,
                'data_integrity_verified': estimate.verify_integrity()[0]
            },
            'attached_documents': [
                {
                    'type': 'technical_sanction',
                    'reference': estimate.technical_sanction_no,
                    'date': estimate.approved_at.isoformat() if estimate.approved_at else None
                },
                {
                    'type': 'ssr_reference',
                    'version': estimate.ssr_version.version_number,
                    'effective_from': estimate.ssr_version.effective_from.isoformat()
                }
            ]
        }
        
        return package

```

### File: `backend/apps/ssr/api/__init__.py`

```python

```

### File: `backend/apps/ssr/api/explorer_views.py`

```python
"""
apps/ssr/api/explorer_views.py — SSR Explorer API.

Provides frontend-compatible endpoints for browsing and searching
ingested SSR data with support for:
- Multi-sheet tabs
- Merged header expansion
- Paginated row access
- Full-text search
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Prefetch

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response, paginated_response
from apps.ssr.models import (
    SSRSourceFile, SSRSheet, SSRMarkdownPage,
    SSRTableBlock, SSRRow, SSRCell, SSRItem,
    SSRExtractedTable, SSRFileDataset, SSRTableGroup, SSRNormalizedTableRow,
    SSRCanonicalTable, SSRCanonicalRow, SSRHeaderGroup
)
from apps.ssr.serializers import (
    SSRSourceFileDetailSerializer, SSRSheetSerializer,
    SSRMarkdownPageDetailSerializer, SSRTableBlockSerializer,
    SSRItemSerializer, SSRExtractedTableSerializer,
    SSRFileDatasetSerializer, SSRTableGroupSerializer, SSRNormalizedTableRowSerializer,
    SSRCanonicalTableSerializer, SSRCanonicalRowSerializer
)
from apps.ssr.services.file_dataset_service import FileDatasetBuildService


class SSRExplorerPagination(LimitOffsetPagination):
    default_limit = 100
    max_limit = 1000


class SSRExplorerViewSet(TenantScopedViewSetMixin, viewsets.ViewSet):
    """SSR Explorer — browse source files, sheets, pages, and search."""

    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def source_files(self, request):
        """List all source files with metadata."""
        tenant = self.get_tenant()
        files = SSRSourceFile.objects.filter(
            tenant=tenant
        ).order_by("-uploaded_at")

        serializer = SSRSourceFileDetailSerializer(files, many=True)
        return success_response(serializer.data)

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/sheets")
    def sheets(self, request, source_pk=None):
        """Get sheets for an Excel source file."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(
                id=source_pk, tenant=tenant
            )
        except (SSRSourceFile.DoesNotExist, ValueError):
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        if source_file.file_type != "excel":
            return error_response("Not an Excel file")

        sheets = SSRSheet.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("sheet_index")

        serializer = SSRSheetSerializer(sheets, many=True)
        return success_response({
            "source_file": SSRSourceFileDetailSerializer(source_file).data,
            "sheets": serializer.data,
        })

    @action(detail=False, methods=["get"], url_path="sheets/(?P<sheet_pk>[^/.]+)/data")
    def sheet_data(self, request, sheet_pk=None):
        """
        Paginated row data for a sheet — optimized for virtual scrolling.
        Supports both Excel (metadata JSON) and PDF (SSRRow/SSRCell).
        """
        tenant = self.get_tenant()
        try:
            sheet = SSRSheet.objects.get(id=sheet_pk, tenant=tenant)
        except (SSRSheet.DoesNotExist, ValueError):
            return error_response("Sheet not found", status_code=status.HTTP_404_NOT_FOUND)

        # Handle Excel (Stored in Metadata)
        metadata_rows = sheet.metadata.get("rows", [])
        if metadata_rows:
            limit = int(request.GET.get("limit", 100))
            offset = int(request.GET.get("offset", 0))
            
            page_data = metadata_rows[offset : offset + limit]
            
            serialized_rows = []
            for row in page_data:
                cells = []
                for idx, val in enumerate(row.get("values", [])):
                    cells.append({
                        "col": idx,
                        "value": val,
                        "type": "string", # Excel values are usually pre-formatted in row_data
                        "merged": False,
                    })
                
                serialized_rows.append({
                    "row_index": row.get("row_index"),
                    "row_type": row.get("row_type"),
                    "cells": cells,
                })

            return paginated_response(
                serialized_rows,
                total_count=len(metadata_rows),
            )

        # Fallback to PDF Structure (SSRRow/SSRCell)
        rows_qs = SSRRow.objects.filter(
            tenant=tenant, table__page__source_file=sheet.source_file,
        ).order_by("row_index").prefetch_related(
            Prefetch("ssrcell_set", queryset=SSRCell.objects.order_by("column_index"))
        )

        paginator = SSRExplorerPagination()
        page = paginator.paginate_queryset(rows_qs, request)

        serialized_rows = []
        for row in page:
            cells = [
                {
                    "col": cell.column_index,
                    "value": cell.value,
                    "type": cell.data_type,
                    "merged": cell.is_merged,
                }
                for cell in row.ssrcell_set.all()
            ]
            serialized_rows.append({
                "row_index": row.row_index,
                "row_type": row.row_type,
                "cells": cells,
            })

        return paginated_response(
            serialized_rows,
            total_count=rows_qs.count(),
        )

    @action(detail=False, methods=["get"], url_path="pages/(?P<page_pk>[^/.]+)/data")
    def page_data(self, request, page_pk=None):
        """Get detailed data for a specific PDF page."""
        tenant = self.get_tenant()
        try:
            page = SSRMarkdownPage.objects.get(id=page_pk, tenant=tenant)
        except (SSRMarkdownPage.DoesNotExist, ValueError):
            return error_response("Page not found", status_code=status.HTTP_404_NOT_FOUND)

        table_blocks = SSRTableBlock.objects.filter(
            tenant=tenant, page=page,
        ).prefetch_related(
            Prefetch("ssrrow_set", queryset=SSRRow.objects.order_by("row_index"))
        )
        
        extracted_tables = SSRExtractedTable.objects.filter(
            tenant=tenant, markdown_page=page,
        ).order_by("table_index")

        page_serializer = SSRMarkdownPageDetailSerializer(page)
        tables_serializer = SSRTableBlockSerializer(table_blocks, many=True)
        extracted_serializer = SSRExtractedTableSerializer(extracted_tables, many=True)

        return success_response({
            "page": page_serializer.data,
            "tables": tables_serializer.data,
            "layout_tables": tables_serializer.data,
            "extracted_tables": extracted_serializer.data,
        })

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/pdf-pages")
    def pdf_pages(self, request, source_pk=None):
        """Get all markdown pages for a PDF source file."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(
                id=source_pk, tenant=tenant, file_type="pdf"
            )
        except (SSRSourceFile.DoesNotExist, ValueError):
            return error_response("PDF source file not found", status_code=status.HTTP_404_NOT_FOUND)

        pages = SSRMarkdownPage.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("page_number")

        serializer = SSRMarkdownPageDetailSerializer(pages, many=True)
        return success_response(serializer.data)

    @action(detail=False, methods=["get"])
    def search(self, request):
        """
        Full-text search across SSR items.
        Params: q (required), sheet_id (optional)
        """
        query = request.GET.get("q", "").strip()
        if not query:
            return error_response("Missing query parameter 'q'")

        tenant = self.get_tenant()
        qs = SSRItem.objects.filter(
            tenant=tenant,
        ).filter(
            Q(item_code__icontains=query)
            | Q(description__icontains=query)
            | Q(category__icontains=query)
            | Q(chapter__icontains=query)
        )

        sheet_id = request.GET.get("sheet_id")
        if sheet_id:
            qs = qs.filter(sheet_id=sheet_id)

        qs = qs.order_by("-confidence")[:100]

        serializer = SSRItemSerializer(qs, many=True)
        return success_response(
            {
                "query": query,
                "count": len(serializer.data),
                "items": serializer.data,
            }
        )

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.ssr.models import SSRSourceFile, SSRExtractedTable
from apps.ssr.serializers import SSRExtractedTableSerializer


class ExtractedTablesListView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, source_file_id):
        tenant = self.get_tenant()

        source_file = SSRSourceFile.objects.filter(
            id=source_file_id,
            tenant=tenant,
        ).first()

        if not source_file:
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        tables = SSRExtractedTable.objects.filter(
            tenant=tenant,
            source_file=source_file,
        ).order_by("page_number", "table_index")

        table_type = request.query_params.get("type")
        page_number = request.query_params.get("page")

        if table_type:
            tables = tables.filter(detected_table_type=table_type)

        if page_number:
            tables = tables.filter(page_number=page_number)

        return success_response({
            "source_file": {
                "id": source_file.id,
                "file_name": source_file.file_name,
                "file_type": source_file.file_type,
                "upload_status": source_file.upload_status,
            },
            "count": tables.count(),
            "data": SSRExtractedTableSerializer(tables, many=True).data,
        })


class ExtractedTableDetailView(TenantScopedViewSetMixin, APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, table_id):
        tenant = self.get_tenant()

        table = SSRExtractedTable.objects.filter(
            id=table_id,
            tenant=tenant,
        ).first()

        if not table:
            return error_response("Extracted table not found", status_code=status.HTTP_404_NOT_FOUND)

        return success_response(SSRExtractedTableSerializer(table).data)

class FileDatasetViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    """
    Manage logical datasets built from extracted tables.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = SSRFileDatasetSerializer
    pagination_class = SSRExplorerPagination

    def get_queryset(self):
        tenant = self.get_tenant()
        return SSRFileDataset.objects.filter(
            tenant=tenant
        ).order_by("-updated_at")

    @action(detail=False, methods=["post"], url_path="source-files/(?P<source_pk>[^/.]+)/build")
    def build(self, request, source_pk=None):
        """Build or rebuild dataset for a source file asynchronously."""
        tenant = self.get_tenant()
        try:
            source_file = SSRSourceFile.objects.get(id=source_pk, tenant=tenant)
        except SSRSourceFile.DoesNotExist:
            return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

        try:
            from apps.ssr.tasks.ingestion_tasks import build_file_dataset_task
            
            # Create or update dataset to 'processing' state
            dataset, _ = SSRFileDataset.objects.update_or_create(
                tenant=tenant,
                source_file=source_file,
                defaults={
                    "name": f"Dataset for {source_file.file_name}",
                    "status": "processing",
                    "created_by": request.user,
                }
            )

            # Trigger background task
            async_result = build_file_dataset_task.apply_async(
                args=[source_file.id, request.user.id],
                queue="ingestion"
            )

            # Store the task ID for cancellation support
            dataset.celery_task_id = async_result.id
            dataset.save(update_fields=["celery_task_id"])

            return success_response({
                "message": "Dataset build started in the background",
                "status": "processing",
                "celery_task_id": async_result.id,
                "dataset": SSRFileDatasetSerializer(dataset).data
            }, status_code=status.HTTP_202_ACCEPTED)
        except Exception as e:
            return error_response(f"Failed to start build: {str(e)}")

    @action(detail=True, methods=["post"])
    def stop(self, request, pk=None):
        """Stop/Cancel an active dataset build task."""
        dataset = self.get_object()
        if dataset.status != "processing":
            return error_response("Dataset is not in processing state", status_code=status.HTTP_400_BAD_REQUEST)

        task_id = dataset.celery_task_id
        if task_id:
            from config.celery import app as celery_app
            celery_app.control.revoke(task_id, terminate=True)
            
        dataset.metadata = dataset.metadata or {}
        dataset.status = "failed"
        dataset.metadata["error"] = "Build cancelled by user"
        dataset.celery_task_id = None
        dataset.save(update_fields=["status", "metadata", "celery_task_id"])
        
        return success_response({"message": "Dataset build stopped", "status": "failed"})

    @action(detail=False, methods=["get"], url_path="source-files/(?P<source_pk>[^/.]+)/summary")
    def source_file_summary(self, request, source_pk=None):
        """Get dataset summary for a source file if it exists."""
        tenant = self.get_tenant()
        dataset = SSRFileDataset.objects.filter(tenant=tenant, source_file_id=source_pk).first()
        if not dataset:
            return success_response({
                "exists": False,
                "status": "not_built",
                "dataset": None,
            })
        return success_response({
            "exists": True,
            "status": dataset.status,
            "dataset": SSRFileDatasetSerializer(dataset).data
        })

    @action(detail=True, methods=["get"])
    def groups(self, request, pk=None):
        """List table groups in this dataset."""
        dataset = self.get_object()
        groups = SSRTableGroup.objects.filter(
            tenant=dataset.tenant,
            dataset=dataset
        ).order_by("display_name")
        return success_response(SSRTableGroupSerializer(groups, many=True).data)


class TableGroupRowsView(TenantScopedViewSetMixin, APIView):
    """
    Paginated rows for a specific table group.
    Supports search, filtering, and full-text search (PostgreSQL).
    """
    permission_classes = [IsAuthenticated]
    pagination_class = SSRExplorerPagination

    def get(self, request, group_id):
        tenant = self.get_tenant()

        try:
            group = SSRTableGroup.objects.get(id=group_id, tenant=tenant)
        except SSRTableGroup.DoesNotExist:
            return error_response(
                "Table group not found",
                status_code=status.HTTP_404_NOT_FOUND,
            )

        rows_qs = SSRNormalizedTableRow.objects.filter(
            tenant=tenant,
            

... TRUNCATED. Original file length: 22771 characters ...
```

### File: `backend/apps/ssr/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SSRSourceFileViewSet, SSRMarkdownPageViewSet,
    SSRItemStagingViewSet, SSRItemViewSet,
    SSRIngestionTaskViewSet,
)
from .explorer_views import (
    SSRExplorerViewSet, ExtractedTablesListView, ExtractedTableDetailView,
    FileDatasetViewSet, TableGroupRowsView,
    SSRCanonicalTableViewSet, SSRCanonicalRowView
)
from .version_views import SSRVersionViewSet

router = DefaultRouter()
router.register(r"source-files", SSRSourceFileViewSet, basename="ssr-source-file")
router.register(r"markdown-pages", SSRMarkdownPageViewSet, basename="ssr-markdown-page")
router.register(r"staging-items", SSRItemStagingViewSet, basename="ssr-staging-item")
router.register(r"versions", SSRVersionViewSet, basename="ssr-version")
router.register(r"items", SSRItemViewSet, basename="ssr-item")
router.register(r"file-datasets", FileDatasetViewSet, basename="ssr-file-dataset")
router.register(r"canonical-tables", SSRCanonicalTableViewSet, basename="ssr-canonical-table")
router.register(r"ingestion-tasks", SSRIngestionTaskViewSet, basename="ssr-ingestion-task")

# Explorer routes
explorer_router = DefaultRouter()
explorer_router.register(r"explorer", SSRExplorerViewSet, basename="ssr-explorer")
explorer_router.register(r"file-datasets", FileDatasetViewSet, basename="ssr-file-dataset")

urlpatterns = [
    path("", include(router.urls)),
    path("", include(explorer_router.urls)),
    path(
        "source-files/<int:pk>/process/",
        SSRSourceFileViewSet.as_view({"post": "process"}),
        name="ssr-source-file-process",
    ),
    path(
        "source-files/<int:pk>/pages/",
        SSRSourceFileViewSet.as_view({"get": "pages"}),
        name="ssr-source-file-pages",
    ),
    path(
        "staging-items/bulk-promote/",
        SSRItemStagingViewSet.as_view({"post": "bulk_promote"}),
        name="ssr-staging-bulk-promote",
    ),
    path(
        "staging-items/bulk-review/",
        SSRItemStagingViewSet.as_view({"post": "bulk_review"}),
        name="ssr-staging-bulk-review",
    ),
    path(
        "staging-items/review-queue/",
        SSRItemStagingViewSet.as_view({"get": "review_queue"}),
        name="ssr-staging-review-queue",
    ),
    path(
        "explorer/source-files/<int:source_file_id>/extracted-tables/",
        ExtractedTablesListView.as_view(),
        name="ssr-extracted-tables",
    ),
    path(
        "explorer/extracted-tables/<int:table_id>/",
        ExtractedTableDetailView.as_view(),
        name="ssr-extracted-table-detail",
    ),
    path(
        "file-datasets/groups/<int:group_id>/rows/",
        TableGroupRowsView.as_view(),
        name="ssr-file-dataset-group-rows",
    ),
    path(
        "canonical-tables/<int:table_id>/rows/",
        SSRCanonicalRowView.as_view(),
        name="ssr-canonical-table-rows",
    ),
]

```

### File: `backend/apps/ssr/api/version_views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from django.core.exceptions import ValidationError
import uuid

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import SSRVersion, SSRItem
from apps.ssr.serializers import SSRVersionSerializer


class SSRVersionViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    """Endpoint for SSR version lifecycle."""

    serializer_class = SSRVersionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SSRVersion.objects.filter(
            tenant=self.get_tenant()
        ).order_by("-effective_from")

    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        version = self.get_object()
        try:
            version.activate(request.user)
            return success_response(
                message=f"Activated SSR version {version.name}",
            )
        except ValidationError as e:
            return error_response(str(e))

    @action(detail=True, methods=["post"], url_path="create-revision")
    def create_revision(self, request, pk=None):
        src = self.get_object()
        tenant = self.get_tenant()
        
        effective_from = request.data.get("effective_from")
        if effective_from:
            from django.utils.dateparse import parse_date
            parsed_date = parse_date(str(effective_from))
            if not parsed_date:
                return error_response("Invalid effective_from date. Use YYYY-MM-DD")
        else:
            parsed_date = src.effective_from

        try:
            new_version = SSRVersion.objects.create(
                tenant=tenant,
                name=request.data.get("name", f"{src.name} (Rev)"),
                version_number=request.data.get(
                    "version_number", f"{src.version_number}.1"
                ),
                version_code=request.data.get(
                    "version_code", f"{src.version_code}_rev"
                ),
                effective_from=parsed_date,
                department=src.department,
                region=src.region,
                schedule_type=src.schedule_type,
                base_version=src,
                status="draft",
                uploaded_by=request.user,
            )

            # Safe clone: create NEW SSRItem objects with fresh UUIDs
            # and reset all validation/checksum state
            items_to_create = []
            seen_codes = set()
            
            for item in src.items.all():
                if item.item_code in seen_codes:
                    continue
                seen_codes.add(item.item_code)
                
                items_to_create.append(
                    SSRItem(
                        tenant=tenant,
                        version=new_version,
                        uuid=uuid.uuid4(),  # Fresh UUID — never copy
                        item_code=item.item_code,
                        description=item.description,
                        unit=item.unit,
                        rate=item.rate,
                        labour_rate=item.labour_rate,
                        material_rate=item.material_rate,
                        machinery_rate=item.machinery_rate,
                        category=item.category,
                        chapter=item.chapter,
                        subchapter=item.subchapter,
                        source_file=item.source_file,
                        sheet=item.sheet,
                        page=item.page,
                        confidence=item.confidence,
                        raw_row_data=item.raw_row_data,
                        normalized_data=item.normalized_data,
                        metadata_json=item.metadata_json,
                        # Explicitly reset validation state
                        is_validated=False,
                        validation_errors=[],
                        created_by=request.user,
                    )
                )

            SSRItem.objects.bulk_create(items_to_create, batch_size=500)

            # Update item count on new version from DB to be 100% accurate
            new_version.total_items = new_version.items.count()
            
            # Re-validate all cloned items since bulk_create bypasses .save()
            for item in new_version.items.all():
                item.validate_rates()
                
            new_version.save(update_fields=["total_items"])

            ser = SSRVersionSerializer(new_version)
            return success_response(
                ser.data, message="New revision created"
            )
        except Exception as e:
            return error_response(str(e))

    @action(detail=False, methods=["get"], url_path="available")
    def available(self, request):
        schedule_type = request.GET.get("schedule_type")
        department = request.GET.get("department")

        tenant = self.get_tenant()
        queryset = SSRVersion.objects.filter(
            tenant=tenant, status="active"
        )
        if schedule_type:
            queryset = queryset.filter(schedule_type=schedule_type)
        if department:
            queryset = queryset.filter(department=department)

        ser = SSRVersionSerializer(queryset, many=True)
        return success_response(ser.data)

```

### File: `backend/apps/ssr/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.ssr.models import (
    SSRSourceFile, SSRIngestionTask, SSRMarkdownPage,
    SSRItemStaging, SSRVersion, SSRItem, SSRSheet,
)
from apps.ssr.serializers import (
    SSRSourceFileSerializer, SSRIngestionTaskSerializer,
    SSRMarkdownPageSerializer, SSRItemStagingSerializer,
    SSRVersionSerializer, SSRItemSerializer,
)
from apps.ssr.tasks.ingestion_tasks import process_ssr_upload, ai_semantic_reconstruction
from apps.ssr.services.promotion_service import PromotionService


class SSRSourceFileViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRSourceFile.objects.all()
    serializer_class = SSRSourceFileSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # TenantScopedViewSetMixin handles the tenant injection via super().perform_create()
        # but we also want to track the user who uploaded it.
        serializer.save(
            tenant=self.get_tenant(),
            uploaded_by=self.request.user
        )

    @action(detail=True, methods=["post"])
    def process(self, request, pk=None):
        """
        Trigger ingestion pipeline for an uploaded file.
        Harden: Use atomic lock to prevent duplicate task creation.
        """
        from django.db import transaction
        
        tenant = self.get_tenant()
        
        with transaction.atomic():
            # Lock the source file to prevent concurrent process triggers
            source_file = SSRSourceFile.objects.select_for_update().get(
                id=pk, tenant=tenant
            )

            if source_file.upload_status == "processing":
                return error_response("File is already being processed")

            # Check if there is already a pending task for this file
            existing_task = SSRIngestionTask.objects.filter(
                tenant=tenant,
                source_file=source_file,
                status__in=["pending", "processing"]
            ).exists()
            
            if existing_task:
                return error_response("An ingestion task is already active for this file")

            source_file.upload_status = "processing"
            source_file.save(update_fields=["upload_status"])

            task = SSRIngestionTask.objects.create(
                tenant=tenant,
                source_file=source_file,
                task_type=source_file.file_type,
                file_name=source_file.file_name,
                status="pending",
            )

            from apps.ssr.tasks.ingestion_tasks import process_ssr_upload

            async_result = process_ssr_upload.apply_async(
                args=[source_file.id, task.id],
                queue="ingestion",
            )

        return success_response(
            {
                "task_id": task.id,
                "celery_task_id": async_result.id,
            },
            message="SSR ingestion pipeline started",
            status_code=status.HTTP_202_ACCEPTED,
        )

    @action(detail=False, methods=["post"])
    def purge(self, request):
        """
        CRITICAL: Delete all SSR-related data for the current tenant.
        Requires ADMIN role and a unique confirmation phrase.
        """
        tenant = self.get_tenant()
        user_role = getattr(request.user, "role", "")
        
        # 1. Role Check
        if user_role != "ADMIN" and not request.user.is_superuser:
            raise PermissionDenied("Only ADMIN users can purge SSR data")

        # 2. Confirmation Phrase Check
        # FIX: Use schema_name as fallback if subdomain is missing
        subdomain = getattr(tenant, "subdomain", tenant.schema_name)
        expected_phrase = f"PURGE-{subdomain.upper()}"
        confirm_phrase = request.data.get("confirm_phrase")
        
        if confirm_phrase != expected_phrase:
            return error_response(
                f"Confirmation required. Send 'confirm_phrase': '{expected_phrase}' in request body.",
                status_code=status.HTTP_400_BAD_REQUEST
            )

        # 3. Execution
        # Delete in order of dependencies
        SSRItemStaging.objects.filter(tenant=tenant).delete()
        SSRMarkdownPage.objects.filter(tenant=tenant).delete()
        SSRSheet.objects.filter(tenant=tenant).delete()
        SSRIngestionTask.objects.filter(tenant=tenant).delete()
        
        # Bypass ProtectedDeleteManager for force purge
        SSRItem._base_manager.filter(tenant=tenant).delete()
        SSRVersion._base_manager.filter(tenant=tenant).delete()
        
        # Finally delete source files
        count = SSRSourceFile.objects.filter(tenant=tenant).delete()[0]

        return success_response(
            {"deleted_count": count},
            message=f"Purged all SSR data for tenant {tenant.name}",
        )

    @action(detail=True, methods=["get"])
    def pages(self, request, pk=None):
        source_file = self.get_object()
        if source_file.file_type != "pdf":
            return error_response("Not a PDF file")

        pages = SSRMarkdownPage.objects.filter(
            tenant=self.get_tenant(),
            source_file=source_file,
        ).order_by("page_number")

        serializer = SSRMarkdownPageSerializer(pages, many=True)
        return success_response(serializer.data)


class SSRMarkdownPageViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SSRMarkdownPage.objects.all()
    serializer_class = SSRMarkdownPageSerializer
    permission_classes = [IsAuthenticated]


class SSRItemStagingViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRItemStaging.objects.all()
    serializer_class = SSRItemStagingSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["post"])
    def bulk_promote(self, request):
        staging_ids = request.data.get("staging_ids", [])
        version_id = request.data.get("version_id")

        if not staging_ids or not version_id:
            return error_response("Missing staging_ids or version_id")

        service = PromotionService()
        promoted_count = service.bulk_promote_staging_items(
            staging_ids=staging_ids,
            version_id=version_id,
            tenant_id=self.get_tenant().id,
            user_id=request.user.id,
        )

        return success_response(
            {"promoted_count": promoted_count},
            message=f"Promoted {promoted_count} items",
        )

    @action(detail=False, methods=["post"])
    def bulk_review(self, request):
        """
        Mark staging items as 'reviewed' so they can be promoted.
        This is the step BEFORE promotion.

        Payload: { "staging_ids": [1, 2, 3], "action": "review" | "reject" }
        """
        staging_ids = request.data.get("staging_ids", [])
        action = request.data.get("action", "review")

        if action not in ("review", "reject"):
            return error_response("Action must be 'review' or 'reject'")

        new_status = "reviewed" if action == "review" else "rejected"

        updated = SSRItemStaging.objects.filter(
            id__in=staging_ids,
            tenant=self.get_tenant(),
            review_status="pending",
        ).update(review_status=new_status)

        return success_response(
            {"updated_count": updated, "new_status": new_status},
            message=f"Marked {updated} items as {new_status}",
        )

    @action(detail=False, methods=["get"])
    def review_queue(self, request):
        """Get items needing review."""
        min_confidence = float(request.GET.get("min_confidence", "0.7"))
        task_id = request.GET.get("task_id")

        service = PromotionService()
        items = service.get_staging_items_for_review(
            tenant_id=self.get_tenant().id,
            task_id=task_id,
            min_confidence=min_confidence,
        )

        serializer = self.get_serializer(items, many=True)
        return success_response(
            serializer.data,
            message=f"{items.count()} items in review queue",
        )

    @action(detail=False, methods=["post"])
    def ai_reconstruct(self, request):
        """Trigger AI semantic reconstruction on pending items."""
        task_id = request.data.get("task_id")

        if not task_id:
            return error_response("task_id is required")

        ai_semantic_reconstruction.delay(task_id)
        return success_response(
            message="AI reconstruction started",
        )


class SSRItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = SSRItem.objects.all()
    serializer_class = SSRItemSerializer
    permission_classes = [IsAuthenticated]


class SSRIngestionTaskViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = SSRIngestionTask.objects.all()
    serializer_class = SSRIngestionTaskSerializer
    permission_classes = [IsAuthenticated]

```

### File: `backend/apps/tender/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TenderViewSet, TenderItemViewSet, ContractorViewSet,
    BidViewSet, BidItemViewSet, ComparativeStatementViewSet,
    WorkOrderViewSet
)

router = DefaultRouter()
router.register(r'tenders', TenderViewSet, basename='tender')
router.register(r'contractors', ContractorViewSet, basename='contractor')
router.register(r'bids', BidViewSet, basename='bid')
router.register(r'comparative-statements', ComparativeStatementViewSet, basename='comparative-statement')
router.register(r'work-orders', WorkOrderViewSet, basename='work-order')

urlpatterns = [
    path('', include(router.urls)),
    
    # Tender Items nested
    path('tenders/<int:tender_pk>/items/', TenderItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='tender-item-list'),
    path('tenders/<int:tender_pk>/items/<int:pk>/', TenderItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='tender-item-detail'),
    
    # Bid Items nested
    path('bids/<int:bid_pk>/items/', BidItemViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='bid-item-list'),
    path('bids/<int:bid_pk>/items/<int:pk>/', BidItemViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='bid-item-detail'),
]

```

### File: `backend/apps/tender/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from decimal import Decimal
import datetime

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.tender.models import (
    Tender, TenderItem, Contractor, Bid, BidItem,
    ComparativeStatement, WorkOrder,
)
from apps.tender.serializers import (
    TenderSerializer, TenderItemSerializer, ContractorSerializer,
    BidSerializer, BidItemSerializer, ComparativeStatementSerializer,
    WorkOrderSerializer,
)
# from apps.tender.services.tender_service import TenderService # Placeholder if not exists
from apps.estimator.models import ProjectEstimate


class TenderViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = TenderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tender.objects.filter(tenant=self.get_tenant()).select_related(
            "estimate", "estimate__ssr_version"
        )

    @action(detail=False, methods=["post"], url_path="create-from-estimate")
    def create_from_estimate(self, request):
        estimate_id = request.data.get("estimate_id")
        if not estimate_id:
            return error_response("estimate_id is required")

        try:
            estimate = ProjectEstimate.objects.get(
                id=estimate_id, tenant=self.get_tenant()
            )
        except ProjectEstimate.DoesNotExist:
            return error_response("Estimate not found", status_code=status.HTTP_404_NOT_FOUND)

        if estimate.status not in ("approved", "locked"):
            return error_response("Only approved or locked estimates can be used")

        from apps.core.financial import get_active_policy
        policy = get_active_policy(self.get_tenant().id, estimate.ssr_version_id)
        
        if policy:
            em_rate = policy.earnest_money_rate
            sd_rate = policy.security_deposit_rate
        else:
            em_rate = Decimal("0.01")
            sd_rate = Decimal("0.05")

        tender = Tender.objects.create(
            tenant=self.get_tenant(),
            estimate=estimate,
            tender_number=f"TND-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}",
            title=estimate.title,
            department=estimate.department or "",
            location=getattr(estimate, "location", ""),
            work_description=f"Tender generated from estimate {estimate.estimate_number}",
            estimated_amount=estimate.net_amount,
            earnest_money=estimate.net_amount * em_rate,
            security_deposit=estimate.net_amount * sd_rate,
            status="draft",
            is_ssr_based=True,
        )

        for boq in estimate.boq_items.all():
            TenderItem.objects.create(
                tenant=self.get_tenant(),
                tender=tender,
                boq_item=boq,
                item_number=boq.item_number,
                description=boq.description,
                unit=boq.unit,
                estimated_quantity=boq.quantity,
                estimated_rate=boq.rate,
                estimated_amount=boq.total_amount,
                ssr_item=boq.ssr_item if boq.is_ssr_based else None,
                ssr_rate=boq.original_ssr_rate,
            )

        return success_response(
            TenderSerializer(tender).data,
            message="Tender created from estimate",
            status_code=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"])
    def evaluate_bids(self, request, pk=None):
        tender = self.get_object()
        # In case TenderService isn't fully implemented, provide error if missing
        try:
            from apps.tender.services.tender_service import TenderService
            service = TenderService()
            results = service.evaluate_bids(tender)
            return success_response(
                {"evaluated_bids": len(results)},
                message="Bid evaluation complete",
            )
        except (ImportError, Exception) as e:
            return error_response(str(e))


class TenderItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = TenderItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return TenderItem.objects.filter(
            tenant=self.get_tenant(),
            tender_id=self.kwargs["tender_pk"],
        )


class ContractorViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ContractorSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Contractor.objects.filter(tenant=self.get_tenant())


class BidViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = BidSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Bid.objects.filter(tenant=self.get_tenant())


class BidItemViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = BidItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BidItem.objects.filter(
            tenant=self.get_tenant(),
            bid_id=self.kwargs["bid_pk"],
        )


class ComparativeStatementViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = ComparativeStatementSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ComparativeStatement.objects.filter(tenant=self.get_tenant())


class WorkOrderViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    serializer_class = WorkOrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WorkOrder.objects.filter(tenant=self.get_tenant())

```

### File: `backend/apps/tender/views.py`

```python
from django.shortcuts import render

# Create your views here.

```

### File: `backend/apps/vision/urls.py`

```python
from django.urls import path
from .api import SiteCaptureUploadView, SiteCaptureListView

urlpatterns = [
    path('upload/<int:project_id>/', SiteCaptureUploadView.as_view(), name='vision-upload'),
    path('captures/', SiteCaptureListView.as_view(), name='vision-list'),
]

```

### File: `backend/apps/workflow/api/urls.py`

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ApprovalWorkflowViewSet, ApprovalInstanceViewSet,
    ApprovalStepViewSet, NotificationViewSet
)

router = DefaultRouter()
router.register(r'workflows', ApprovalWorkflowViewSet, basename='workflow-config')
router.register(r'approvals', ApprovalInstanceViewSet, basename='approval')
router.register(r'approval-steps', ApprovalStepViewSet, basename='approval-step')
router.register(r'notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('', include(router.urls)),
]

```

### File: `backend/apps/workflow/api/views.py`

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.core.api.mixins import TenantScopedViewSetMixin
from apps.core.api.responses import success_response, error_response
from apps.workflow.models import (
    ApprovalWorkflow,
    ApprovalInstance,
    ApprovalStep,
    Notification,
)
from apps.workflow.serializers import (
    ApprovalWorkflowSerializer,
    ApprovalInstanceSerializer,
    ApprovalStepSerializer,
    NotificationSerializer,
)
from apps.workflow.services.workflow_service import WorkflowService


class ApprovalWorkflowViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ApprovalWorkflow.objects.all()
    serializer_class = ApprovalWorkflowSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalWorkflow.objects.filter(tenant=self.get_tenant())


class ApprovalInstanceViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = ApprovalInstance.objects.all()
    serializer_class = ApprovalInstanceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalInstance.objects.filter(tenant=self.get_tenant())

    @action(detail=False, methods=["get"])
    def my_approvals(self, request):
        status_filter = request.query_params.get("status", "pending")
        queryset = self.get_queryset().filter(current_approver=request.user)
        if status_filter != "all":
            queryset = queryset.filter(current_status=status_filter)

        serializer = self.get_serializer(queryset, many=True)
        return success_response(serializer.data)

    @action(detail=True, methods=["post"])
    def process_approval(self, request, pk=None):
        instance = self.get_object()
        decision = request.data.get("decision")
        remarks = request.data.get("remarks", "")

        if decision not in ["approved", "rejected", "return"]:
            return error_response("Invalid decision")

        service = WorkflowService()
        try:
            instance = service.process_approval(
                instance, request.user, decision, remarks
            )
            return success_response(ApprovalInstanceSerializer(instance).data)
        except Exception as e:
            return error_response(str(e))


class ApprovalStepViewSet(TenantScopedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = ApprovalStep.objects.all()
    serializer_class = ApprovalStepSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ApprovalStep.objects.filter(tenant=self.get_tenant())


class NotificationViewSet(TenantScopedViewSetMixin, viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(
            tenant=self.get_tenant(), user=self.request.user
        )

    @action(detail=False, methods=["post"])
    def mark_read(self, request):
        self.get_queryset().update(is_read=True)
        return success_response(message="All notifications marked as read")

```

### File: `backend/apps/workflow/views.py`

```python
from django.shortcuts import render

# Create your views here.

```

### File: `backend/config/middleware.py`

```python
"""
config/middleware.py — Tenant resolution middleware v2.

CHANGELOG v2:
  - Uses domain_resolver for robust subdomain extraction
  - Handles multi-level domains (api.tenant-a.mc.gov.in)
  - Still falls back to user.tenant for API-only clients
  - No default tenant fallback (fail-safe)
"""

import threading
from django.utils.deprecation import MiddlewareMixin
from apps.core.models import Client, Domain
from apps.core.domain_resolver import extract_tenant_subdomain

_request_local = threading.local()


def get_current_tenant():
    """Get the tenant (core.Client) from current request context."""
    return getattr(_request_local, "tenant", None)


class TenantMiddleware(MiddlewareMixin):
    """
    Resolves and injects the tenant into every request.

    Resolution order:
      1. Subdomain lookup (via robust domain resolver)
      2. Authenticated user's tenant
      3. None (no default fallback — prevents data leaks)
    """

    def process_request(self, request):
        host = request.get_host()
        tenant = None

        # 1. Subdomain lookup — using robust resolver
        subdomain = extract_tenant_subdomain(host)
        if subdomain:
            domain_obj = (
                Domain.objects.filter(domain__iexact=subdomain)
                .select_related("tenant")
                .first()
            )
            if domain_obj and domain_obj.tenant.is_active:
                tenant = domain_obj.tenant

        # 2. Authenticated user's tenant
        if not tenant:
            if (
                hasattr(request, "user")
                and hasattr(request.user, "is_authenticated")
                and request.user.is_authenticated
            ):
                user_tenant = getattr(request.user, "tenant", None)
                if (
                    user_tenant
                    and isinstance(user_tenant, Client)
                    and user_tenant.is_active
                ):
                    tenant = user_tenant

        # 3. No default fallback — tenant remains None if unresolved

        request.tenant = tenant
        _request_local.tenant = tenant

    def process_response(self, request, response):
        _request_local.tenant = None
        return response

    def process_exception(self, request, exception):
        _request_local.tenant = None
        return None

```

### File: `backend/config/urls.py`

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # JWT Auth
    path("api/v1/auth/token/", TokenObtainPairView.as_view(), name="token_obtain"),
    path("api/v1/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Versioned API endpoints
    path("api/v1/core/", include("apps.core.api.urls")),
    path("api/v1/ssr/", include("apps.ssr.api.urls")),
    path("api/v1/estimator/", include("apps.estimator.api.urls")),
    path("api/v1/workflow/", include("apps.workflow.api.urls")),
    path("api/v1/tender/", include("apps.tender.api.urls")),
    path("api/v1/billing/", include("apps.billing.api.urls")),
    path("api/v1/ai/", include("apps.ai_agent.api.urls")),
    path("api/v1/analytics/", include("apps.analytics.api.urls")),
    path("api/v1/documents/", include("apps.documents.urls")),
    path("api/v1/vision/", include("apps.vision.urls")),
]

if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

```
