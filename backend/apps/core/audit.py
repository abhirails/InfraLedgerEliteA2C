"""
Centralized audit logging service.

Usage:
    from apps.core.audit import audit
    
    audit.log(
        action="approve",
        obj=estimate,
        user=request.user,
        request=request,
        changes={"status": {"old": "draft", "new": "approved"}},
        details="Estimate approved by EE",
    )
"""

import logging
from django.contrib.contenttypes.models import ContentType
from apps.core.models import AuditLog

logger = logging.getLogger(__name__)


class AuditService:
    """
    Centralized audit logging.
    
    DESIGN DECISIONS:
      - Never fails the parent transaction if audit logging fails
      - Captures request context (IP, user agent, path)
      - Snapshots object state for reproducibility
      - Cannot be deleted (enforced at model level)
    """

    def log(
        self,
        action: str,
        obj,
        user=None,
        request=None,
        before_state: dict = None,
        after_state: dict = None,
        changes: dict = None,
        details: str = "",
        metadata: dict = None,
        user_id: int = None,
    ):
        """
        Create an audit log entry.
        
        This method is designed to NEVER raise exceptions that would
        roll back the parent transaction. Audit logging is important
        but should not break business operations.
        """
        try:
            content_type = ContentType.objects.get_for_model(obj.__class__)
            object_id = str(obj.pk)
            object_repr = str(obj)[:500]

            # Extract request context
            ip_address = None
            user_agent = ""
            request_path = ""
            request_method = ""

            if request:
                ip_address = self._get_client_ip(request)
                user_agent = getattr(request, "META", {}).get("HTTP_USER_AGENT", "")[:1000]
                request_path = getattr(request, "path", "")[:500]
                request_method = getattr(request, "method", "")[:10]

            # Build state snapshots
            before = before_state or {}
            after = after_state or self._snapshot_object(obj)

            AuditLog.objects.create(
                tenant_id=obj.tenant_id,
                user=user,
                user_id=user_id if user_id and not user else getattr(user, 'id', None),
                content_type=content_type,
                object_id=object_id,
                object_repr=object_repr,
                action=action,
                action_details=details,
                before_state=before,
                after_state=after,
                changes=changes or {},
                ip_address=ip_address,
                user_agent=user_agent,
                request_path=request_path,
                request_method=request_method,
                metadata=metadata or {},
            )

        except Exception as e:
            # CRITICAL: Never let audit logging failure break the business operation
            logger.error(
                "AUDIT LOG FAILURE: action=%s obj=%s user=%s error=%s",
                action,
                f"{obj.__class__.__name__}#{getattr(obj, 'pk', '?')}",
                getattr(user, "username", "anonymous"),
                str(e)[:500],
            )

    def _snapshot_object(self, obj) -> dict:
        """
        Create a lightweight snapshot of an object's state.
        Only captures simple field values, not relations.
        """
        snapshot = {}
        for field in obj._meta.get_fields():
            if hasattr(field, "attname") and not field.primary_key:
                try:
                    value = getattr(obj, field.attname, None)
                    # Only include serializable types
                    if value is None:
                        snapshot[field.name] = None
                    elif isinstance(value, (str, int, float, bool)):
                        snapshot[field.name] = value
                    elif hasattr(value, "isoformat"):
                        snapshot[field.name] = value.isoformat()
                    else:
                        snapshot[field.name] = str(value)
                except Exception:
                    pass
        return snapshot

    def _get_client_ip(self, request) -> str | None:
        """Extract client IP from request, respecting X-Forwarded-For."""
        x_forwarded_for = getattr(request, "META", {}).get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            return x_forwarded_for.split(",")[0].strip()
        return getattr(request, "META", {}).get("REMOTE_ADDR")

    def get_object_history(self, obj, tenant_id: int = None, limit: int = 100):
        """Get audit history for a specific object."""
        content_type = ContentType.objects.get_for_model(obj.__class__)
        qs = AuditLog.objects.filter(
            content_type=content_type,
            object_id=str(obj.pk),
        )
        if tenant_id:
            qs = qs.filter(tenant_id=tenant_id)
        return qs.order_by("-created_at")[:limit]

    def get_tenant_history(self, tenant_id: int, action: str = None, limit: int = 100):
        """Get recent audit history for a tenant."""
        qs = AuditLog.objects.filter(tenant_id=tenant_id)
        if action:
            qs = qs.filter(action=action)
        return qs.order_by("-created_at")[:limit]

    def get_user_history(self, user_id: int, tenant_id: int = None, limit: int = 100):
        """Get recent audit history for a user."""
        qs = AuditLog.objects.filter(user_id=user_id)
        if tenant_id:
            qs = qs.filter(tenant_id=tenant_id)
        return qs.order_by("-created_at")[:limit]


# Singleton instance for easy import
audit = AuditService()
