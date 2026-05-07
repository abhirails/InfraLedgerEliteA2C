#!/usr/bin/env python
"""
Seed script — creates initial data for development/demo.

Uses core.Client as the tenant model (NOT apps.tenant.models.Tenant).
All ForeignKeys point to core.Client.
"""

import os
import django
import random
import datetime
from decimal import Decimal

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.core.models import Client, Domain  # core.Client, NOT tenant.Tenant
from apps.estimator.models import ProjectEstimate, BOQItem
from apps.tender.models import Tender, Contractor, Bid, BidItem, TenderItem
from apps.ssr.models import SSRVersion, SSRItem
from apps.user.models import User


def seed():
    # ---- CREATE DEFAULT TENANT ----
    default_tenant, created = Client.objects.get_or_create(
        schema_name="public",
        defaults={
            "name": "Default Organization",
            "is_default": True,
            "is_active": True,
            "tier": "enterprise",
            "daily_ai_cost_limit": 500.00,
        },
    )
    if not created:
        # Ensure existing tenant has required fields
        Client.objects.filter(pk=default_tenant.pk).update(
            is_default=True, is_active=True
        )

    # Create domain
    Domain.objects.get_or_create(
        domain="localhost",
        defaults={"tenant": default_tenant, "is_primary": True},
    )

    # Ensure admin user
    admin_user, _ = User.objects.get_or_create(
        username="admin",
        defaults={"is_superuser": True, "is_staff": True, "tenant": default_tenant, "role": "ADMIN"},
    )
    if _:
        admin_user.set_password("admin123")
        admin_user.save()

    # ---- 1) SSR VERSION ----
    ssr_v, _ = SSRVersion.objects.get_or_create(
        tenant=default_tenant,
        version_number="2023-24",
        defaults={
            "name": "SSR 2023-24",
            "schedule_type": "ssr",
            "department": "PWD",
            "version_code": "ssr_2023-24_pwd",
            "effective_from": datetime.date(2023, 4, 1),
            "uploaded_by": admin_user,
            "status": "active",
            "is_latest": True,
        },
    )

    # Add SSR items
    for i in range(1, 11):
        rate = Decimal(random.randint(1000, 5000))
        SSRItem.objects.get_or_create(
            tenant=default_tenant,
            version=ssr_v,
            item_code=f"SSR-{i:03d}",
            defaults={
                "description": f"Item {i} - Civil Work Description",
                "unit": "MTR",
                "rate": rate,
                "labour_rate": Decimal(random.randint(200, 800)),
                "material_rate": Decimal(random.randint(100, 400)),
                "machinery_rate": Decimal(random.randint(150, 600)),
                "category": "Civil",
                "chapter": "Roads",
                "subchapter": "Bridges",
            },
        )

    # ---- 2) ESTIMATE ----
    estimate, _ = ProjectEstimate.objects.get_or_create(
        tenant=default_tenant,
        estimate_number="EST-001",
        defaults={
            "ssr_version": ssr_v,
            "title": "New Rural Road",
            "location": "District-X",
            "department": "PWD",
            "total_amount": Decimal("0.00"),
            "net_amount": Decimal("0.00"),
        },
    )

    # BOQ Items — quantity and rate are generated ONCE, total = qty × rate
    for ssr_item in SSRItem.objects.filter(version=ssr_v)[:5]:
        qty = Decimal(random.randint(10, 100))
        BOQItem.objects.get_or_create(
            tenant=default_tenant,
            estimate=estimate,
            ssr_item=ssr_item,
            defaults={
                "is_ssr_based": True,
                "item_number": ssr_item.item_code,
                "description": ssr_item.description,
                "unit": ssr_item.unit,
                "rate": ssr_item.rate,
                "quantity": qty,
                "total_amount": ssr_item.rate * qty,  # FIX: qty × rate
            },
        )

    # Recalculate estimate totals
    total = sum(
        boq.total_amount or 0 for boq in estimate.boq_items.all()
    )
    ProjectEstimate.objects.filter(pk=estimate.pk).update(
        total_amount=total,
        net_amount=total,
    )
    estimate.refresh_from_db()

    # ---- 3) CONTRACTOR ----
    contractor, _ = Contractor.objects.get_or_create(
        tenant=default_tenant,
        contractor_code="CTR-001",
        defaults={
            "name": "ABC Constructions Ltd.",
            "type": "pvt_ltd",
            "registration_number": "REG12345",
            "gstin": "27AAAAA1234A1Z5",
        },
    )

    # ---- 4) TENDER ----
    tender, _ = Tender.objects.get_or_create(
        tenant=default_tenant,
        tender_number="TND-001",
        defaults={
            "estimate": estimate,
            "title": "Road Construction – Phase I",
            "department": "PWD",
            "location": "District-X",
            "work_description": "Construction of rural road as per SSR 2023-24 specifications",  # FIX: required field
            "estimated_amount": estimate.total_amount,
            "earnest_money": estimate.total_amount * Decimal("0.02"),
            "security_deposit": estimate.total_amount * Decimal("0.05"),
            "status": "draft",
        },
    )

    # ---- 5) BID ----
    bid, _ = Bid.objects.get_or_create(
        tenant=default_tenant,
        tender=tender,
        contractor=contractor,
        bid_number="BID-001",
        defaults={
            "bid_amount": estimate.total_amount * Decimal("0.98"),
            "status": "draft",
        },
    )

    # Attach bid items
    for boq in estimate.boq_items.all():
        tender_item, _ = TenderItem.objects.get_or_create(
            tenant=default_tenant,
            tender=tender,
            boq_item=boq,
            defaults={
                "item_number": boq.item_number,
                "description": boq.description,
                "unit": boq.unit,
                "estimated_quantity": boq.quantity,
                "estimated_rate": boq.rate,
                "estimated_amount": boq.total_amount,
            },
        )
        bid_qty = boq.quantity  # FIX: same quantity, not random
        BidItem.objects.get_or_create(
            tenant=default_tenant,
            bid=bid,
            tender_item=tender_item,
            defaults={
                "bid_rate": boq.rate * Decimal("0.95"),
                "bid_quantity": bid_qty,
                "bid_amount": boq.rate * Decimal("0.95") * bid_qty,  # FIX: qty × rate
            },
        )

    print("✅ Seed completed successfully.")


if __name__ == "__main__":
    seed()
