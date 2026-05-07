"""
apps/tenant/models.py — Compatibility shim ONLY.

This module re-exports core.Client as Tenant so that legacy imports
like `from apps.tenant.models import Tenant` still work.

CRITICAL: This module must NOT define any concrete Django models.
All real models live in apps.core.models. The apps.tenant app
exists only for backward-compatible import paths.
"""

from apps.core.models import Client as Tenant  # noqa: F401
from apps.core.models import Domain            # noqa: F401

__all__ = ["Tenant", "Domain"]
