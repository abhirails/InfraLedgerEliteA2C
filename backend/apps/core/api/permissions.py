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
