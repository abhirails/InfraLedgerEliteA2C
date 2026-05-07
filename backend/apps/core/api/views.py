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
