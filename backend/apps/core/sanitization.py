"""
apps/core/sanitization.py

Centralized sanitization utilities for InfraLedger Elite.
Designed to handle dirty data from SSR Excel/PDF imports.
"""

import re
import logging
from decimal import Decimal, InvalidOperation
from typing import Any, Optional

logger = logging.getLogger(__name__)

def clean_text(value: Any) -> str:
    """
    Robust text cleaning for SSR data.
    - Handles smart quotes (curly quotes)
    - Strips whitespace
    - Normalizes newlines and extra spaces
    """
    if value is None:
        return ""
    
    # Convert to string and handle smart quotes/dashes
    text = str(value)
    text = (
        text.replace("“", "").replace("”", "")
        .replace("‘", "").replace("’", "")
        .replace("—", "-").replace("…", " ")
    )
    
    # Normalize whitespace
    text = " ".join(text.replace("\n", " ").replace("\r", " ").split()).strip()
    return text

def to_decimal(value: Any) -> Optional[Decimal]:
    """
    Safe decimal conversion with sanitization.
    - Handles smart quotes, currencies, and common junk values like 'NA', '-', 'null'.
    - Returns None instead of raising exceptions.
    """
    if value is None:
        return None

    if isinstance(value, Decimal):
        return value

    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            return None

    text = clean_text(value)
    
    # Hard-coded junk values mapping to None
    junk_values = {"", " ", "null", "-", "na", "n/a", "none", "nil", "—", "…", "“”"}
    if text.lower() in junk_values:
        return None

    # Remove formatting and common currency symbols
    text = (
        text.replace(",", "")
        .replace("₹", "")
        .replace("Rs.", "")
        .replace("Rs", "")
        .replace("USD", "")
        .strip()
    )

    if not text:
        return None

    # Match numeric patterns: e.g. "123.45", "-123"
    # We look for the first occurrence of a number-like string
    match = re.search(r"-?\d+(\.\d+)?", text)
    if not match:
        return None

    try:
        val = match.group(0)
        # Final check: ensure the matched value is actually a valid decimal
        return Decimal(val)
    except (InvalidOperation, ValueError, TypeError):
        return None

def is_valid_decimal(value: Any) -> bool:
    """Check if a value can be converted to a valid Decimal."""
    return to_decimal(value) is not None
