"""
Centralized Financial Logic for InfraLedger Elite A2C.

This module contains the single source of truth for all financial
calculations (deductions, savings, tax, over-billing).
"""

import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional
from django.db.models import Q


def calculate_savings(estimated_amount: Decimal, bid_amount: Decimal) -> dict:
    """Calculate absolute and percentage savings/excess."""
    saving_amt = estimated_amount - bid_amount
    saving_pct = (saving_amt / estimated_amount * 100) if estimated_amount > 0 else 0
    return {
        "amount": saving_amt.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
        "percentage": saving_pct.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
    }


def calculate_deductions(gross_amount: Decimal, config: dict) -> list:
    """
    Calculate standard deductions.
    config: {
        'apply_security': bool,
        'security_deposit_total': Decimal,
        'tds_pct': Decimal (default 2.0),
        'labor_cess_pct': Decimal (default 1.0)
    }
    """
    deductions = []

    # 1. Security Deposit
    if config.get("apply_security"):
        amt = config.get("security_deposit_total", Decimal("0"))
        deductions.append({
            "type": "security",
            "description": "Security Deposit Recovery",
            "amount": amt.quantize(Decimal("0.01")),
        })

    # 2. TDS (Income Tax)
    tds_pct = config.get("tds_pct", Decimal("2.0"))
    tds_amt = gross_amount * (tds_pct / 100)
    deductions.append({
        "type": "tax",
        "description": f"Income Tax (TDS {tds_pct}%)",
        "amount": tds_amt.quantize(Decimal("0.01")),
        "percentage": tds_pct,
    })

    # 3. Labor Cess
    cess_pct = config.get("labor_cess_pct", Decimal("1.0"))
    cess_amt = gross_amount * (cess_pct / 100)
    deductions.append({
        "type": "cess",
        "description": f"Labor Cess ({cess_pct}%)",
        "amount": cess_amt.quantize(Decimal("0.01")),
        "percentage": cess_pct,
    })

    return deductions


def get_active_policy(
    tenant_id: int,
    ssr_version_id: Optional[int] = None,
    on_date: Optional[datetime.date] = None,
) -> Optional[FinancialPolicy]:
    """
    Return the active financial policy for a tenant.

    Preference order:
    1. active policy tied to supplied SSR version
    2. latest active general policy for the date
    3. None
    """
    from apps.core.models import FinancialPolicy
    effective_date = on_date or datetime.date.today()

    qs = FinancialPolicy.objects.filter(
        tenant_id=tenant_id,
        is_active=True,
        effective_from__lte=effective_date,
    ).filter(
        Q(effective_to__isnull=True) | Q(effective_to__gte=effective_date)
    )

    if ssr_version_id:
        version_policy = qs.filter(ssr_version_id=ssr_version_id).order_by(
            "-effective_from"
        ).first()
        if version_policy:
            return version_policy

    return qs.filter(ssr_version__isnull=True).order_by("-effective_from").first() or qs.order_by(
        "-effective_from"
    ).first()


def get_default_rates() -> dict[str, Decimal]:
    """Safe fallback rates when no FinancialPolicy has been configured."""
    return {
        "earnest_money_rate": Decimal("0.0100"),
        "security_deposit_rate": Decimal("0.0500"),
        "labour_cess_rate": Decimal("0.0100"),
        "gst_rate": Decimal("0.1800"),
        "contingency_rate": Decimal("0.0300"),
        "royalty_rate": Decimal("0.0500"),
        "tds_rate": Decimal("0.0200"),
        "retention_rate": Decimal("0.0500"),
    }


def check_overbilling(
    current_qty: Decimal,
    previous_qty: Decimal,
    estimated_qty: Decimal,
    tolerance_pct: Decimal = Decimal("0"),
) -> dict:
    """
    Validate if the current billing item exceeds the estimated quantity.
    Returns status and deviation info.
    """
    cumulative = previous_qty + current_qty
    allowed_qty = estimated_qty * (1 + (tolerance_pct / 100))

    exceeded = cumulative > allowed_qty
    deviation_amt = cumulative - estimated_qty
    deviation_pct = (deviation_amt / estimated_qty * 100) if estimated_qty > 0 else 0

    return {
        "is_exceeded": exceeded,
        "cumulative_quantity": cumulative,
        "deviation_amount": deviation_amt,
        "deviation_percentage": deviation_pct,
        "allowed_quantity": allowed_qty,
    }
