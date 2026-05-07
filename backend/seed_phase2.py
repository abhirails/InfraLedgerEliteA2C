#!/usr/bin/env python
import os, django, random, datetime
from decimal import Decimal
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

# FIX: Use core.Client instead of tenant shim
from apps.core.models import Client
from apps.estimator.models import ProjectEstimate
from apps.ssr.models import SSRVersion, SSRItem
from apps.user.models import User

def seed():
    # FIX: Use Client, not Tenant
    default_tenant, _ = Client.objects.get_or_create(
        schema_name="public",
        defaults={
            "name": "Default Organization",
            "is_default": True,
            "is_active": True,
            "tier": "enterprise",
            "daily_ai_cost_limit": Decimal("500.00"),
        }
    )

    admin_user = User.objects.filter(is_superuser=True).first()

    ssr_v, _ = SSRVersion.objects.get_or_create(
        tenant=default_tenant,
        version_number="2024-25",
        defaults={
            "name": "SSR 2024-25",
            "schedule_type": "ssr",
            "department": "PWD",
            "version_code": "ssr_2024-25_pwd",
            "effective_from": datetime.date(2024, 4, 1),
            "uploaded_by": admin_user,
            "status": "active",
            "is_latest": False,
        }
    )

    estimate, _ = ProjectEstimate.objects.get_or_create(
        tenant=default_tenant,
        estimate_number="EST-002",
        defaults={
            "ssr_version": ssr_v,
            "title": "Urban Drainage System",
            "total_amount": Decimal('0.00'),
            "net_amount": Decimal('0.00')
        }
    )

    print(f"Seeded ProjectEstimate: {estimate.title}")

if __name__ == "__main__":
    seed()
