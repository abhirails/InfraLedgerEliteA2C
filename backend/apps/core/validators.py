"""
apps/core/validators.py

Shared decimal/financial validators.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Optional

from django.core.exceptions import ValidationError

from apps.core.sanitization import to_decimal


def validate_positive_decimal(value: Any, field_name: str = "value") -> Decimal:
    dec = to_decimal(value)
    if dec is None:
        raise ValidationError(f"{field_name} must be a valid number")
    if dec < Decimal("0"):
        raise ValidationError(f"{field_name} cannot be negative")
    return dec


def validate_quantity(value: Any) -> Decimal:
    dec = validate_positive_decimal(value, "quantity")
    if dec == 0:
        raise ValidationError("quantity must be greater than zero")
    return dec


def validate_rate(value: Any) -> Decimal:
    dec = validate_positive_decimal(value, "rate")
    return dec


def validate_amount_consistency(
    quantity: Any,
    rate: Any,
    amount: Any,
    tolerance: Decimal = Decimal("0.01"),
) -> bool:
    qty = validate_quantity(quantity)
    rt = validate_rate(rate)
    amt = validate_positive_decimal(amount, "amount")

    expected = qty * rt
    if abs(expected - amt) > tolerance:
        raise ValidationError(
            f"Amount mismatch: quantity × rate = {expected}, but amount = {amt}"
        )
    return True


def validate_rate_deviation(
    proposed_rate: Any,
    reference_rate: Any,
    allowed_percent: Decimal = Decimal("5.00"),
) -> bool:
    proposed = validate_rate(proposed_rate)
    reference = validate_rate(reference_rate)

    if reference == 0:
        return True

    deviation = abs((proposed - reference) / reference) * Decimal("100")
    if deviation > allowed_percent:
        raise ValidationError(
            f"Rate deviation {deviation:.2f}% exceeds allowed {allowed_percent}%"
        )
    return True
