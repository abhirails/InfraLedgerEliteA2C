#!/usr/bin/env python
"""
Seed additional tenders for development/demo.
"""

import os
import django
import random
import datetime
from decimal import Decimal

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.core.models import Client  # NOT apps.tenant.models
from apps.estimator.models import ProjectEstimate
from apps.tender.models import Tender, Contractor, Bid, TenderItem
from apps.user.models import User


def seed():
    default_tenant = Client.objects.filter(is_default=True).first()
    if not default_tenant:
        print("Run seed_full.py first to create default tenant.")
        return

    estimate = ProjectEstimate.objects.filter(tenant=default_tenant).first()
    if not estimate:
        print("Run seed_full.py first to create an estimate.")
        return

    # 1. Create Contractors
    contractors_data = [
        {"name": "BuildWell Constructions Ltd.", "code": "CTR-002", "type": "pvt_ltd"},
        {"name": "Apex Infra Projects", "code": "CTR-003", "type": "partnership"},
    ]

    for data in contractors_data:
        Contractor.objects.get_or_create(
            tenant=default_tenant,
            contractor_code=data["code"],
            defaults={
                "name": data["name"],
                "type": data["type"],
                "registration_number": f"REG-{random.randint(1000, 9999)}",
            },
        )

    # 2. Create Tender
    tender, _ = Tender.objects.get_or_create(
        tenant=default_tenant,
        tender_number="TND-002",
        defaults={
            "estimate": estimate,
            "title": "Urban Drainage System - Phase II",
            "department": "PWD",
            "location": "City-Z",
            "work_description": "Construction of storm water drainage system with RCC pipes",  # FIX: required field
            "estimated_amount": estimate.total_amount,
            "earnest_money": Decimal("50000.00"),
            "security_deposit": Decimal("100000.00"),
            "status": "published",
        },
    )

    # 3. Create Bids
    for contractor in Contractor.objects.filter(tenant=default_tenant):
        bid_qty_multiplier = Decimal(str(random.uniform(0.9, 1.1)))
        bid, created = Bid.objects.get_or_create(
            tenant=default_tenant,
            tender=tender,
            contractor=contractor,
            defaults={
                "bid_number": f"BID-{contractor.contractor_code}",
                "bid_amount": tender.estimated_amount * bid_qty_multiplier,
                "status": "submitted",
            },
        )

    print("✅ Tender seed completed.")


if __name__ == "__main__":
    seed()
