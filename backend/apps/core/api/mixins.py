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
