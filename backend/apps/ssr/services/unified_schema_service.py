"""
apps/ssr/services/unified_schema_service.py

UNIFIED schema detection, header normalization, and table classification.

This module replaces:
  - apps/documents/services/dynamic_schema_service.py
  - apps/ssr/services/dynamic_schema_service.py

All other modules should import from HERE.
"""

import re
import hashlib
import json
import logging
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


HEADER_KEYWORDS = {
    "sr", "sr.", "no", "item", "description", "unit", "rate",
    "amount", "quantity", "qty", "chapter", "page", "source",
    "reference", "specification", "particulars"
}


def _clean_cell(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _looks_numeric(value: str) -> bool:
    value = value.strip()
    if not value:
        return False
    return bool(re.fullmatch(r"[\d,]+(\.\d+)?", value))


def is_probable_header_row(cells: List[Any]) -> bool:
    """
    Returns True only if the row strongly looks like a table header.
    Important: SSR item rows like:
    28 | HELICONIA ANY TYPE | 18 X 18 | 60 CM TO 75 CM | 70
    must NOT become headers.
    """
    cleaned = [_clean_cell(c) for c in cells if _clean_cell(c)]
    if not cleaned:
        return False

    joined = " ".join(cleaned).lower()

    keyword_hits = sum(1 for k in HEADER_KEYWORDS if k in joined)
    numeric_count = sum(1 for c in cleaned if _looks_numeric(c))
    long_text_count = sum(1 for c in cleaned if len(c) > 20)

    # Strong header indicators
    has_header_keywords = keyword_hits >= 2

    # Data row indicators
    starts_with_number = _looks_numeric(cleaned[0]) if cleaned else False
    has_many_numbers = numeric_count >= 2
    has_item_like_description = long_text_count >= 1

    # If it starts with item number and has rate/size, it is likely data, not header.
    if starts_with_number and has_many_numbers:
        return False

    if starts_with_number and has_item_like_description:
        return False

    return has_header_keywords


# ═══════════════════════════════════════════════════════════════════════
# PRIMITIVE HELPERS
# ═══════════════════════════════════════════════════════════════════════

def make_hash(payload: Any) -> str:
    """SHA256 hash of any JSON-serializable value."""
    return hashlib.sha256(
        json.dumps(
            make_json_safe(payload),
            sort_keys=True,
            default=str,
        ).encode("utf-8")
    ).hexdigest()


def make_json_safe(value: Any) -> Any:
    """Recursively convert to JSON-safe types."""
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, (int, float, str)):
        return value
    if isinstance(value, set):
        return sorted(make_json_safe(v) for v in value)
    if isinstance(value, dict):
        return {str(k): make_json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [make_json_safe(v) for v in value]
    try:
        import datetime
        if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
            return value.isoformat()
    except Exception:
        pass
    try:
        return str(value)
    except Exception:
        return None


def safe_decimal(value: Any) -> Optional[Decimal]:
    """Convert any value to Decimal. Returns None for unparseable values."""
    if value is None:
        return None
    if isinstance(value, Decimal):
        return value
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError):
            return None

    text = str(value).strip()
    if not text or text.lower() in {
        "na", "n/a", "-", "nil", "null", "—", "–", "''", '""',
    }:
        return None

    text = text.replace(",", "").replace("₹", "").replace("Rs.", "").replace("Rs", "").strip()
    if not text:
        return None

    match = re.search(r"-?\d+\.?\d*(?:[eE][+-]?\d+)?", text)
    if not match:
        return None
    try:
        return Decimal(match.group(0))
    except (InvalidOperation, ValueError):
        return None


def safe_int(value: Any) -> Optional[int]:
    dec = safe_decimal(value)
    if dec is not None:
        try:
            return int(dec)
        except (ValueError, OverflowError):
            return None
    return None


def normalize_label(label: Any) -> str:
    """Normalize a column header for comparison."""
    text = str(label or "").strip().lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", "_", text)
    return text.strip("_")


# ═══════════════════════════════════════════════════════════════════════
# PROMOTED FIELD SYNONYMS — Civil Engineering Domain
# ═══════════════════════════════════════════════════════════════════════

PROMOTED_SYNONYMS = {
    "sr_no": [
        "sr_no", "srno", "sr", "s_no", "sno", "sl_no", "serial_no",
        "serial", "no", "s_no",
    ],
    "item_no": [
        "item_no", "item_number", "item", "code", "ssr_item_no",
        "item_code", "ssr_code", "ref_no",
    ],
    "description": [
        "description", "particular", "particulars", "details",
        "content", "item_description", "description_of_item",
        "description_of_work", "name_of_work", "specification",
    ],
    "unit": [
        "unit", "units", "uom", "unit_of_measurement", "unit_of_measure",
    ],
    "rate": [
        "rate", "amount", "price", "unit_rate", "basic_rate",
        "completed_rate", "completed_item_rate", "rate_rs",
        "rate_in_rs", "unit_price",
    ],
    "quantity": [
        "quantity", "qty", "quantities", "nos",
    ],
    "page_no": [
        "page", "page_no", "page_number", "page_no_from_to",
    ],
    "lead_km": [
        "lead", "lead_km", "lead_in_km", "lead_in_kilometer",
        "distance", "distance_in_km",
    ],
    "no_of_trips": [
        "no_of_trips", "trips", "no_trips", "no_of_leads",
    ],
    "km_done": [
        "km_done", "km",
    ],
    "labour_rate": [
        "labour", "labour_rate", "labor_rate", "labour_amount",
    ],
    "material_rate": [
        "material", "material_rate", "material_amount",
    ],
    "machinery_rate": [
        "machinery", "machinery_rate", "machinery_amount",
        "equipment_rate",
    ],
    "chapter": [
        "chapter", "classification", "group", "sub_head",
    ],
    "category": [
        "category", "sub_category", "sub_category_name",
    ],
}

# Pre-compute reverse lookup: normalized_synonym → promoted_key
_SYNONYM_LOOKUP: Dict[str, str] = {}
for _promoted_key, _synonyms in PROMOTED_SYNONYMS.items():
    for _syn in _synonyms:
        _SYNONYM_LOOKUP[normalize_label(_syn)] = _promoted_key


def infer_promoted_field(label: Any) -> Optional[str]:
    """Determine the canonical field name for a column header."""
    return _SYNONYM_LOOKUP.get(normalize_label(label))


# ═══════════════════════════════════════════════════════════════════════
# DATA TYPE INFERENCE
# ═══════════════════════════════════════════════════════════════════════

def infer_data_type(values: List[Any]) -> str:
    """Infer the data type of a column from its sample values."""
    non_empty = [
        v for v in values
        if v is not None
        and str(v).strip()
        and str(v).strip().lower() not in {"-", "na", "n/a", "nil", "null"}
    ]

    if not non_empty:
        return "unknown"

    numeric_count = 0
    long_text_count = 0

    for value in non_empty:
        if safe_decimal(value) is not None:
            numeric_count += 1
        elif len(str(value)) > 70:
            long_text_count += 1

    total = len(non_empty)

    if total > 0:
        if numeric_count / total >= 0.80:
            return "decimal"
        if long_text_count / total >= 0.40:
            return "long_text"

    return "text"


# ═══════════════════════════════════════════════════════════════════════
# ROW CLASSIFICATION — Improved for Civil Engineering
# ═══════════════════════════════════════════════════════════════════════

UNIT_TOKENS = {
    "m", "m2", "m3", "cum", "sqm", "sq.m", "cu.m", "cu.m.",
    "nos", "no", "no.", "kg", "km", "each", "per no.", "per no",
    "brass", "day", "hour", "hr", "litre", "ltr", "mt",
    "rmt", "r.m.", "sqm.", "tonne", "ton", "qtls", "qtl",
    "gallon", "bags", "bag", "set", "lump", "ls", "l.s.",
}


def classify_row(row: List[Any], row_index: int, total_rows: int) -> str:
    """
    Classify a single row as: title, header, subheader, data, footer, blank, formula.

    IMPROVED: Better detection of civil engineering row patterns.
    """
    values = [str(v).strip() for v in row if v is not None and str(v).strip()]

    if not values:
        return "blank"

    text = " ".join(values).lower()

    # Formula rows (lead statement calculations)
    formula_tokens = [
        "n=8", "n = 8", "l/s", "km done", "no. of trips",
        "no of trips", "lead in km", "formula",
    ]
    if any(token in text for token in formula_tokens):
        return "formula"

    # Footer / total rows
    footer_tokens = [
        "total", "grand total", "sub total", "subtotal",
        "note:", "notes:", "contd.", "continued",
    ]
    if any(token in text for token in footer_tokens):
        return "footer"

    # Header rows — strong indicators
    header_tokens = [
        "sr no", "sr. no", "s. no", "s.no", "sl.no",
        "item no", "item code", "description", "particular",
        "content", "unit", "rate", "amount", "page",
        "chapter", "classification", "quantity", "qty",
    ]
    header_hits = sum(1 for token in header_tokens if token in text)

    if header_hits >= 2:
        return "header"

    # Title rows — near top, few cells, mostly text
    if row_index <= 8 and len(values) <= 3:
        # Check if all values are text (no numbers)
        if not any(safe_decimal(v) is not None for v in values):
            return "title"

    # Data row detection — SSR items have a characteristic pattern:
    # item_code + long_description + unit + rate
    has_item_code = _has_item_code(values)
    has_long_text = any(len(v) >= 20 for v in values)
    has_number = any(safe_decimal(v) is not None for v in values)
    has_unit = any(v.lower().rstrip('.') in UNIT_TOKENS for v in values[:8])

    if has_long_text and (has_number or has_item_code):
        return "data"

    if has_item_code and has_unit:
        return "data"

    # Subheader: short text, no meaningful numeric content
    numeric_count = sum(1 for v in values if safe_decimal(v) is not None)
    text_count = len(values) - numeric_count

    if text_count >= 1 and numeric_count <= 1 and len(values) <= 5:
        if not has_item_code:
            return "subheader"

    # Default: treat as data (better false positive than missing data)
    return "data"


def _has_item_code(values: List[str]) -> bool:
    """Detect SSR item code patterns like '1.2.3', '1.2A', 'SSR-001'."""
    for value in values[:5]:
        text = str(value).strip()
        # Pattern: 1.2.3 or 1.2.3A
        if re.match(r"^\d+(\.\d+)+[a-zA-Z]?$", text):
            return True
        # Pattern: SSR-001 or similar
        if re.match(r"^[A-Za-z]{0,5}[-/]?\d+(\.\d+)*$", text):
            return True
    return False


# ═══════════════════════════════════════════════════════════════════════
# HEADER DETECTION & FLATTENING
# ═══════════════════════════════════════════════════════════════════════

def detect_header_rows(table_matrix: List[List[Any]]) -> Dict[str, Any]:
    """
    Detect which rows are headers in a table matrix.
    Returns header row indexes, data start index, and confidence.
    """
    if not table_matrix:
        return {
            "header_row_indexes": [],
            "data_start_index": 0,
            "row_classifications": [],
            "confidence": 0.0,
            "reason": "empty table",
        }

    classifications = [
        classify_row(row, index, len(table_matrix))
        for index, row in enumerate(table_matrix)
    ]

    header_indexes = []
    for index, row_type in enumerate(classifications[:8]):
        if row_type in {"title", "header"}:
            header_indexes.append(index)
        elif header_indexes and row_type == "subheader":
            # Include subheader rows that are part of the header block
            header_indexes.append(index)
        elif header_indexes:
            break

    if not header_indexes:
        # Fallback: find the first row with the most text-like cells
        best_index = 0
        best_score = -1
        for idx, row in enumerate(table_matrix[:5]):
            values = [str(v or "").strip().lower() for v in row if str(v or "").strip()]
            if not values:
                continue
            text = " ".join(values)
            score = sum(1 for w in ["item", "description", "unit", "rate", "no", "page"] if w in text)
            score += 1 if len(values) >= 3 else 0
            numeric_count = sum(1 for v in values if safe_decimal(v) is not None)
            if numeric_count < len(values):
                score += 2
            if score > best_score:
                best_score = score
                best_index = idx

        header_indexes = [best_index]

    data_start = max(header_indexes) + 1

    confidence = (
        0.95 if any(classifications[i] == "header" for i in header_indexes)
        else 0.70 if header_indexes
        else 0.40
    )

    return {
        "header_row_indexes": header_indexes,
        "data_start_index": data_start,
        "row_classifications": classifications,
        "confidence": confidence,
        "reason": f"headers={header_indexes}, data_start={data_start}",
    }


def flatten_headers(
    table_matrix: List[List[Any]],
    header_indexes: List[int],
) -> List[str]:
    """Flatten multi-row headers into a single list of strings."""
    if not table_matrix or not header_indexes:
        max_cols = max((len(r) for r in table_matrix), default=0)
        return [f"Column {i + 1}" for i in range(max_cols)]

    max_cols = max(len(table_matrix[i]) for i in header_indexes if i < len(table_matrix))
    headers = [""] * max_cols

    for row_index in header_indexes:
        if row_index >= len(table_matrix):
            continue
        row = table_matrix[row_index]
        for col_index in range(max_cols):
            value = row[col_index] if col_index < len(row) else ""
            text = str(value or "").strip()
            if not text:
                continue
            if headers[col_index]:
                if text not in headers[col_index]:
                    headers[col_index] = f"{headers[col_index]} {text}"
            else:
                headers[col_index] = text

    return [
        header if header else f"Column {index + 1}"
        for index, header in enumerate(headers)
    ]


# ═══════════════════════════════════════════════════════════════════════
# SCHEMA INFERENCE
# ═══════════════════════════════════════════════════════════════════════

def infer_schema(
    flattened_headers: List[str],
    sample_rows: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Build a schema from flattened headers and sample data rows.
    Each column gets a key, label, data_type, and promoted field mapping.
    """
    columns = []
    normalized_header_map = {}

    for index, header in enumerate(flattened_headers):
        key = f"col_{index + 1:03d}"

        values = [row.get(key) or row.get(header) for row in sample_rows]

        promoted = infer_promoted_field(header)

        column = {
            "key": key,
            "label": header,
            "normalized_label": normalize_label(header),
            "data_type": infer_data_type(values),
            "promoted": promoted,
            "source_headers": [header],
        }

        columns.append(column)

        # Multiple lookup paths for row data access
        normalized_header_map[key] = key
        normalized_header_map[header] = key
        normalized_header_map[normalize_label(header)] = key

    return {
        "columns": columns,
        "normalized_header_map": normalized_header_map,
    }


# ═══════════════════════════════════════════════════════════════════════
# TABLE SIMILARITY — Improved weighted scoring
# ═══════════════════════════════════════════════════════════════════════

def calculate_table_similarity(
    schema_a: Dict[str, Any],
    schema_b: Dict[str, Any],
) -> float:
    """
    Compute similarity between two table schemas.
    
    IMPROVED: Weights promoted field overlap more heavily than
    raw header label overlap, because headers vary wildly in
    civil engineering documents (e.g., "Rate Rs." vs "Unit Rate"
    vs "Completed Item Rate" all map to promoted=rate).
    """
    cols_a = schema_a.get("columns", [])
    cols_b = schema_b.get("columns", [])

    labels_a = {c.get("normalized_label") for c in cols_a if c.get("normalized_label")}
    labels_b = {c.get("normalized_label") for c in cols_b if c.get("normalized_label")}

    promoted_a = {c.get("promoted") for c in cols_a if c.get("promoted")}
    promoted_b = {c.get("promoted") for c in cols_b if c.get("promoted")}

    if not labels_a and not labels_b:
        return 0.0

    # Jaccard similarity on normalized labels (light weight)
    label_union = labels_a.union(labels_b)
    label_intersection = labels_a.intersection(labels_b)
    label_score = len(label_intersection) / len(label_union) if label_union else 0.0

    # Promoted field overlap (heavy weight — this is the domain signal)
    promoted_union = promoted_a.union(promoted_b)
    promoted_score = (
        len(promoted_a.intersection(promoted_b)) / len(promoted_union)
        if promoted_union else 0.0
    )

    # Type match among intersecting labels
    type_match = 0
    for h in label_intersection:
        type_a = next(
            (c["data_type"] for c in cols_a if normalize_label(c["label"]) == h), None
        )
        type_b = next(
            (c["data_type"] for c in cols_b if normalize_label(c["label"]) == h), None
        )
        if type_a and type_b and type_a == type_b:
            type_match += 1
    type_score = (type_match / len(label_intersection)) if label_intersection else 0.0

    # Column count similarity
    count_diff = abs(len(cols_a) - len(cols_b)) / max(len(cols_a), len(cols_b), 1)
    count_score = 1.0 - count_diff

    # Weighted: promoted overlap is the strongest signal
    return (
        (label_score * 0.25)
        + (promoted_score * 0.40)
        + (type_score * 0.15)
        + (count_score * 0.20)
    )


# ═══════════════════════════════════════════════════════════════════════
# HEADER SIGNATURE & ROW SIGNATURE
# ═══════════════════════════════════════════════════════════════════════

def make_header_signature(headers: List[Any]) -> str:
    """
    Generate a stable hash from a list of headers.
    Used for grouping tables with identical header structures.
    """
    normalized = [normalize_label(h) for h in headers if h]
    return make_hash({"headers": sorted(normalized)})


def make_row_signature(
    row_data: Dict[str, Any],
    page_number: int = 0,
    table_index: int = 0,
    row_index: int = 0,
) -> str:
    """
    Generate a unique signature for a row within a document context.
    Used for deduplication during consolidation.
    """
    return make_hash({
        "data": row_data,
        "page": page_number,
        "table": table_index,
        "row": row_index,
    })
