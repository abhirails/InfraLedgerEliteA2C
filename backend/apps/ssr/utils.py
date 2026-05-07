"""
apps/ssr/utils.py

RE-EXPORT SHIM. All implementations live in:
    apps.ssr.services.unified_schema_service

This file exists ONLY for backward compatibility with existing imports.
New code should import directly from unified_schema_service.
"""

# ── Re-export all public symbols ──
from apps.ssr.services.unified_schema_service import (  # noqa: F401
    make_hash,
    make_json_safe,
    safe_decimal,
    safe_int,
    normalize_label,
    infer_promoted_field,
    infer_data_type,
    classify_row,
    detect_header_rows,
    flatten_headers,
    infer_schema,
    calculate_table_similarity,
    make_header_signature,
    make_row_signature,
    PROMOTED_SYNONYMS,
    UNIT_TOKENS,
)

# ── Deprecation notice ──
import warnings

_DID_WARN = False


def _emit_deprecation_warning():
    global _DID_WARN
    if not _DID_WARN:
        warnings.warn(
            "Importing from apps.ssr.utils is deprecated. "
            "Import from apps.ssr.services.unified_schema_service instead.",
            DeprecationWarning,
            stacklevel=3,
        )
        _DID_WARN = True
