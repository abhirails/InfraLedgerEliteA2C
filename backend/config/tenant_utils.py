# backend/config/tenant_utils.py
from config.middleware import get_current_tenant

def tenant_queryset(qs):
    """
    Convenience: filter any queryset by the current tenant.
    Usage: MyModel.objects.all() → tenant_queryset(MyModel.objects.all())
    """
    tenant = get_current_tenant()
    if tenant:
        return qs.filter(tenant=tenant)
    # SECURITY: Return EMPTY queryset when tenant is missing.
    return qs.none()
