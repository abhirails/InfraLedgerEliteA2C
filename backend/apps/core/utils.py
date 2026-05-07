"""
apps/core/utils.py

GENERIC utilities only. No domain-specific logic.

SSR/engineering-specific helpers (safe_decimal, normalize_label,
PROMOTED_SYNONYMS, etc.) live in apps.ssr.services.unified_schema_service.
Currency/decimal sanitization lives in apps.core.sanitization.
"""

import hashlib
import json
from datetime import date, datetime, time
from decimal import Decimal
from typing import Any


def make_hash(payload: Any) -> str:
    """Generate a consistent SHA256 hash for any serializable payload."""
    return hashlib.sha256(
        json.dumps(make_json_safe(payload), sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()


def make_json_safe(value: Any) -> Any:
    """Convert a value to a JSON-serializable format."""
    if value is None:
        return None

    if isinstance(value, bool):
        return value

    if isinstance(value, (int, float, str)):
        return value

    if isinstance(value, Decimal):
        return str(value)

    if isinstance(value, (datetime, date, time)):
        return value.isoformat()

    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")

    if isinstance(value, set):
        return [make_json_safe(v) for v in value]

    if isinstance(value, dict):
        return {str(k): make_json_safe(v) for k, v in value.items()}

    if isinstance(value, (list, tuple)):
        return [make_json_safe(v) for v in value]

    try:
        return str(value)
    except Exception:
        return None
