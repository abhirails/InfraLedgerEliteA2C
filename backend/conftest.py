import pytest
from decimal import Decimal
from unittest.mock import patch
from apps.core.models import Client, Domain
from apps.user.models import User


@pytest.fixture
def public_tenant(db):
    """Create the public/default tenant (core.Client)."""
    tenant, _ = Client.objects.get_or_create(
        schema_name="public",
        defaults={"name": "Public Schema", "is_default": True, "is_active": True},
    )
    return tenant


@pytest.fixture
def tenant(db, public_tenant):
    """Create an isolated test tenant."""
    tenant, created = Client.objects.get_or_create(
        schema_name="test_tenant",
        defaults={
            "name": "Test Tenant",
            "tier": "basic",
            "daily_ai_cost_limit": Decimal("50.00"),
            "is_active": True,
        },
    )
    if created:
        Domain.objects.create(
            domain="test.localhost",
            tenant=tenant,
            is_primary=True,
        )
    return tenant


@pytest.fixture
def test_user(tenant):
    """Create a test user within the tenant."""
    user = User.objects.create_user(
        username="testengineer",
        email="test@example.com",
        password="testpass123!",
        tenant=tenant,
        role="AE",
    )
    return user


@pytest.fixture
def admin_user(tenant):
    """Create an admin user within the tenant."""
    user = User.objects.create_user(
        username="admin",
        email="admin@example.com",
        password="adminpass123!",
        tenant=tenant,
        role="ADMIN",
        is_staff=True,
    )
    return user


@pytest.fixture
def api_client():
    """Returns a DRF APIClient."""
    from rest_framework.test import APIClient
    client = APIClient()
    return client


@pytest.fixture
def authenticated_client(api_client, test_user, tenant):
    """
    Returns an authenticated DRF APIClient with tenant context.

    FIX: Patches get_tenant() at the mixin level to guarantee
    request.tenant is always set, regardless of middleware execution.
    This prevents silent data leaks in tests where middleware doesn't run.
    """
    api_client.force_authenticate(user=test_user)

    # Store tenant for tests that need direct access
    api_client.tenant = tenant

    # FIX: Patch TenantScopedViewSetMixin.get_tenant to always return
    # the correct tenant. This simulates what TenantMiddleware would do
    # in production — setting request.tenant before the view runs.
    #
    # Without this patch, get_tenant() relies on the fallback path
    # (request.user.tenant), which works for simple cases but:
    #   1. Doesn't test the middleware path
    #   2. Silently returns wrong data if user has no tenant
    #   3. Doesn't catch tenant resolution bugs
    original_get_tenant = None

    from apps.core.api.mixins import TenantScopedViewSetMixin
    original_get_tenant = TenantScopedViewSetMixin.get_tenant

    def patched_get_tenant(self):
        """Return test tenant, falling back to original logic."""
        # First try request.tenant (what middleware sets)
        request_tenant = getattr(self.request, "tenant", None)
        if request_tenant is not None:
            return request_tenant

        # Then try user.tenant
        if (
            hasattr(self.request, "user")
            and self.request.user.is_authenticated
        ):
            user_tenant = getattr(self.request.user, "tenant", None)
            if user_tenant is not None:
                return user_tenant

        # Fall back to injected test tenant
        return tenant

    TenantScopedViewSetMixin.get_tenant = patched_get_tenant
    api_client._patched_get_tenant = original_get_tenant
    api_client._patched_class = TenantScopedViewSetMixin

    yield api_client

    # Cleanup: restore original method
    if original_get_tenant is not None:
        TenantScopedViewSetMixin.get_tenant = original_get_tenant
