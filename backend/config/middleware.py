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
