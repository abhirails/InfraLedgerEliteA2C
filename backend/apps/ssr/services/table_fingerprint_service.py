import json
import re
from collections import Counter
from decimal import Decimal
from typing import Any, Dict, List, Optional, Tuple

from django.db import transaction

from apps.ssr.models import (
    SSRSourceFile,
    SSRExtractedTable,
    SSRTableFingerprint,
)

from apps.ssr.services.unified_schema_service import (
    make_json_safe,
    safe_decimal,
    normalize_label,
    infer_data_type,
)


TABLE_TYPES = [
    "document_index",
    "general_notes",
    "labour_rates",
    "material_rates",
    "machinery_rates",
    "lead_statement",
    "consumption_statement",
    "plant_list",
    "garden_work_items",
    "ssr_items",
    "testing_rates",
    "unknown",
]


INDEX_TERMS = [
    "general notes",
    "labour rates",
    "material rates",
    "machinery rates",
    "lead statement",
    "plant list",
    "items of garden work",
    "consumption",
    "testing",
]


GARDEN_TERMS = [
    "garden",
    "garden soil",
    "plant",
    "plants",
    "planting",
    "soil",
    "manure",
    "turf",
    "lawn",
    "watering",
    "weeding",
    "excavation",
    "digging",
    "landscaping",
    "shrub",
    "tree",
    "sapling",
    "hedge",
    "nursery",
]


LEAD_FORMULA_TERMS = [
    "lead in km",
    "no. of trips",
    "no of trips",
    "km done",
    "n=8",
    "n = 8",
    "l/s",
    "lead statement",
]


LABOUR_TERMS = [
    "labour",
    "labor",
    "mazdoor",
    "mason",
    "carpenter",
    "bhisti",
    "coolie",
    "wages",
]


MATERIAL_TERMS = [
    "material",
    "cement",
    "sand",
    "aggregate",
    "steel",
    "brick",
    "metal",
    "bitumen",
    "lime",
    "murum",
]


MACHINERY_TERMS = [
    "machinery",
    "machine",
    "equipment",
    "roller",
    "excavator",
    "tractor",
    "dozer",
    "mixer",
    "vibrator",
    "compressor",
]


UNIT_TOKENS = {
    "m",
    "m2",
    "m3",
    "cum",
    "sqm",
    "sq.m",
    "cu.m",
    "nos",
    "no",
    "kg",
    "km",
    "each",
    "per no",
    "per no.",
    "brass",
    "day",
    "hour",
    "hr",
    "litre",
    "ltr",
}


class TableFingerprintService:
    """
    Builds fingerprints for extracted tables.

    This service does NOT create final normalized rows.
    It only analyses each raw table and stores:
    - normalized headers
    - promoted fields
    - data type pattern
    - row shape
    - scores
    - predicted table type
    """

    def build_for_source_file(self, source_file: SSRSourceFile) -> Dict[str, Any]:
        tables = list(
            SSRExtractedTable.objects.filter(
                tenant=source_file.tenant,
                source_file=source_file,
            )
        )

        tables.sort(
            key=lambda table: (
                self.get_page_number(table),
                getattr(table, "table_index", 0) or 0,
            )
        )

        created = 0
        updated = 0
        needs_review = 0

        with transaction.atomic():
            for table in tables:
                payload = self.analyze_table(table)

                fingerprint, was_created = SSRTableFingerprint.objects.update_or_create(
                    tenant=source_file.tenant,
                    source_file=source_file,
                    extracted_table=table,
                    defaults=payload,
                )

                if was_created:
                    created += 1
                else:
                    updated += 1

                if fingerprint.needs_review:
                    needs_review += 1

        return {
            "success": True,
            "tables": len(tables),
            "created": created,
            "updated": updated,
            "needs_review": needs_review,
        }

    def analyze_table(self, table: SSRExtractedTable) -> Dict[str, Any]:
        matrix = self.get_table_matrix(table)
        headers, data_rows = self.extract_headers_and_rows(matrix)

        normalized_headers = [normalize_label(h) for h in headers]
        promoted_fields = self.promoted_fields_from_headers(normalized_headers)

        row_shape = self.compute_row_shape(data_rows)
        data_types = self.compute_data_types(data_rows, len(headers))
        content_keywords = self.extract_keywords(data_rows)

        nearby_title = self.get_nearby_title(table)
        scores = self.score_table(
            headers=headers,
            normalized_headers=normalized_headers,
            promoted_fields=promoted_fields,
            data_types=data_types,
            row_shape=row_shape,
            keywords=content_keywords,
            nearby_title=nearby_title,
            rows=data_rows,
        )

        predicted_type, confidence = self.choose_prediction(scores)
        needs_review = confidence < 0.85 or predicted_type == "unknown"

        return {
            "page_number": self.get_page_number(table),
            "table_index": getattr(table, "table_index", 0) or 0,
            "nearby_title": nearby_title,
            "normalized_headers": make_json_safe(normalized_headers),
            "promoted_fields": make_json_safe(promoted_fields),
            "data_types": make_json_safe(data_types),
            "content_keywords": make_json_safe(content_keywords),
            "row_shape": make_json_safe(row_shape),
            "predicted_type": predicted_type,
            "confidence": confidence,
            "scores": make_json_safe(scores),
            "needs_review": needs_review,
            "metadata": make_json_safe({
                "headers": headers,
                "row_count": len(data_rows),
                "column_count": len(headers),
                "method": "weighted_fingerprint_v1",
            }),
        }

    # ------------------------------------------------------------------
    # Compatibility helpers
    # ------------------------------------------------------------------

    def get_page_obj(self, table: SSRExtractedTable):
        return getattr(table, "page", None) or getattr(table, "markdown_page", None)

    def get_page_number(self, table: SSRExtractedTable) -> int:
        page_obj = self.get_page_obj(table)

        return int(
            getattr(page_obj, "page_number", None)
            or getattr(table, "page_number", 0)
            or 0
        )

    def get_nearby_title(self, table: SSRExtractedTable) -> str:
        title = (
            getattr(table, "table_title", None)
            or getattr(table, "title", None)
            or ""
        )

        page_obj = self.get_page_obj(table)
        markdown = ""

        if page_obj:
            markdown = (
                getattr(page_obj, "markdown_text", None)
                or getattr(page_obj, "markdown_content", None)
                or getattr(page_obj, "text_content", None)
                or ""
            )

        context = markdown[:1200] if markdown else ""

        return f"{title}\n{context}".strip()

    def get_table_matrix(self, table: SSRExtractedTable) -> List[List[Any]]:
        raw_table_data = getattr(table, "raw_table_data", None)

        if raw_table_data and isinstance(raw_table_data, list):
            return raw_table_data

        headers = getattr(table, "headers", None) or []
        rows = getattr(table, "rows", None) or []

        matrix = []

        if headers:
            matrix.append(headers)

        for row in rows:
            if isinstance(row, dict):
                if headers:
                    matrix.append([row.get(h, "") for h in headers])
                else:
                    matrix.append(list(row.values()))
            elif isinstance(row, list):
                matrix.append(row)

        return matrix

    # ------------------------------------------------------------------
    # Header / row extraction
    # ------------------------------------------------------------------

    def extract_headers_and_rows(self, matrix: List[List[Any]]) -> Tuple[List[str], List[Dict[str, Any]]]:
        if not matrix:
            return [], []

        header_row_index = self.find_best_header_row(matrix)
        
        if header_row_index == -1:
            # No header detected, use generic columns and all rows as data
            max_cols = max(len(r) for r in matrix) if matrix else 0
            headers = [f"Column {i + 1}" for i in range(max_cols)]
            raw_data_rows = matrix
        else:
            raw_headers = matrix[header_row_index] if header_row_index < len(matrix) else []
            headers = []
            for idx, value in enumerate(raw_headers):
                text = str(value or "").strip()
                headers.append(text or f"Column {idx + 1}")
            raw_data_rows = matrix[header_row_index + 1:]

        data_rows = []
        for row in raw_data_rows:
            row_dict = {}
            for idx, header in enumerate(headers):
                value = row[idx] if idx < len(row) else ""
                row_dict[f"col_{idx + 1:03d}"] = "" if value is None else str(value).strip()
                row_dict[normalize_label(header)] = "" if value is None else str(value).strip()
            data_rows.append(row_dict)

        return headers, data_rows

    def find_best_header_row(self, matrix: List[List[Any]]) -> int:
        from apps.ssr.services.unified_schema_service import is_probable_header_row
        
        best_index = -1
        best_score = -1

        for idx, row in enumerate(matrix[:5]):
            if is_probable_header_row(row):
                # Calculate a score to pick the BEST among multiple probable headers
                values = [str(v or "").strip().lower() for v in row if str(v or "").strip()]
                text = " ".join(values)
                
                score = sum(1 for word in ["item", "description", "unit", "rate", "no", "page"] if word in text) * 10
                if score > best_score:
                    best_score = score
                    best_index = idx

        return best_index

    # ------------------------------------------------------------------
    # Feature extraction
    # ------------------------------------------------------------------

    def promoted_fields_from_headers(self, normalized_headers: List[str]) -> List[str]:
        promoted = []

        for header in normalized_headers:
            if any(token in header for token in ["sr_no", "s_no", "sl_no", "serial"]):
                promoted.append("sr_no")
            elif "item" in header and "description" not in header:
                promoted.append("item_no")
            elif any(token in header for token in ["description", "particular", "content"]):
                promoted.append("description")
            elif "unit" in header or "uom" in header:
                promoted.append("unit")
            elif "rate" in header or "amount" in header or "price" in header:
                promoted.append("rate")
            elif "page" in header:
                promoted.append("page_no")

        return list(dict.fromkeys(promoted))

    def compute_data_types(self, rows: List[Dict[str, Any]], column_count: int) -> List[str]:
        data_types = []

        for idx in range(column_count):
            key = f"col_{idx + 1:03d}"
            values = [row.get(key) for row in rows[:20]]
            data_types.append(infer_data_type(values))

        return data_types

    def compute_row_shape(self, rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not rows:
            return {
                "row_count": 0,
                "long_description_ratio": 0,
                "unit_rate_ratio": 0,
                "formula_ratio": 0,
                "page_range_ratio": 0,
                "numeric_ratio": 0,
            }

        total = len(rows)
        long_description = 0
        unit_rate = 0
        formula = 0
        page_range = 0
        numeric_cells = 0
        total_cells = 0

        for row in rows:
            values = [str(v or "").strip() for v in row.values() if str(v or "").strip()]
            row_text = " ".join(values).lower()

            if any(len(v) >= 100 for v in values):
                long_description += 1

            if self.row_has_unit_rate(row):
                unit_rate += 1

            if any(token in row_text for token in LEAD_FORMULA_TERMS):
                formula += 1

            if re.search(r"\b\d+\s*[-–—]\s*\d+\b", row_text):
                page_range += 1

            for value in values:
                total_cells += 1
                if safe_decimal(value) is not None:
                    numeric_cells += 1

        return {
            "row_count": total,
            "long_description_ratio": long_description / total,
            "unit_rate_ratio": unit_rate / total,
            "formula_ratio": formula / total,
            "page_range_ratio": page_range / total,
            "numeric_ratio": numeric_cells / max(total_cells, 1),
        }

    def extract_keywords(self, rows: List[Dict[str, Any]]) -> List[str]:
        text = json.dumps(make_json_safe(rows[:20]), default=str).lower()

        candidates = (
            INDEX_TERMS
            + GARDEN_TERMS
            + LEAD_FORMULA_TERMS
            + LABOUR_TERMS
            + MATERIAL_TERMS
            + MACHINERY_TERMS
        )

        found = []

        for term in candidates:
            if term in text:
                found.append(term)

        return list(dict.fromkeys(found))

    def row_has_unit_rate(self, row: Dict[str, Any]) -> bool:
        values = [str(v or "").strip() for v in row.values() if str(v or "").strip()]

        has_unit = any(v.lower() in UNIT_TOKENS for v in values)

        numeric_values: List[Decimal] = []

        for value in values:
            dec = safe_decimal(value)
            if dec is not None:
                numeric_values.append(dec)

        meaningful_rate = any(abs(v) >= Decimal("10") for v in numeric_values)

        return has_unit and meaningful_rate

    # ------------------------------------------------------------------
    # Weighted scoring
    # ------------------------------------------------------------------

    def score_table(
        self,
        headers: List[str],
        normalized_headers: List[str],
        promoted_fields: List[str],
        data_types: List[str],
        row_shape: Dict[str, Any],
        keywords: List[str],
        nearby_title: str,
        rows: List[Dict[str, Any]],
    ) -> Dict[str, float]:
        scores = {table_type: 0.0 for table_type in TABLE_TYPES}

        header_blob = " ".join(normalized_headers).lower()
        keyword_blob = " ".join(keywords).lower()
        title_blob = nearby_title.lower()

        has_description = "description" in promoted_fields
        has_rate = "rate" in promoted_fields

        long_desc = row_shape.get("long_description_ratio", 0)
        unit_rate = row_shape.get("unit_rate_ratio", 0)
        formula = row_shape.get("formula_ratio", 0)
        page_range = row_shape.get("page_range_ratio", 0)

        # Generic SSR Items — the default for tables with long descriptions + units/rates
        if long_desc >= 0.20:
            scores["ssr_items"] += 25
        if unit_rate >= 0.20:
            scores["ssr_items"] += 25
        if has_description and has_rate:
            scores["ssr_items"] += 20
        if any(term in keyword_blob for term in ["item", "description", "particular"]):
            scores["ssr_items"] += 15
        # Penalize if it looks like an index instead
        if page_range >= 0.30:
            scores["ssr_items"] -= 25
        if formula >= 0.20:
            scores["ssr_items"] -= 15

        # Labour Rates
        if "rate" in header_blob and any(
            term in keyword_blob or term in title_blob for term in LABOUR_TERMS
        ):
            scores["labour_rates"] += 30
        if unit_rate > 0 and not long_desc:
            scores["labour_rates"] += 15
        if formula >= 0.10:
            scores["labour_rates"] -= 20

        # Material Rates
        if any(term in keyword_blob or term in title_blob for term in MATERIAL_TERMS):
            scores["material_rates"] += 30
        if unit_rate > 0 and not long_desc:
            scores["material_rates"] += 15
        if formula >= 0.10:
            scores["material_rates"] -= 20

        # Machinery Rates
        if any(term in keyword_blob or term in title_blob for term in MACHINERY_TERMS):
            scores["machinery_rates"] += 30
        if unit_rate > 0 and not long_desc:
            scores["machinery_rates"] += 15

        # Lead Statement
        if formula >= 0.15:
            scores["lead_statement"] += 30
        if any(term in keyword_blob for term in LEAD_FORMULA_TERMS):
            scores["lead_statement"] += 25
        # Penalize: SSR items shouldn't score high for lead
        if long_desc >= 0.20 and unit_rate >= 0.20:
            scores["lead_statement"] -= 30

        # Consumption Statement
        if "consumption" in keyword_blob or "consumption" in title_blob:
            scores["consumption_statement"] += 35

        # Plant List
        if "plant list" in keyword_blob or "plant list" in title_blob:
            scores["plant_list"] += 35

        # Garden Work Items — specific subcategory
        if any(term in keyword_blob or term in title_blob for term in GARDEN_TERMS):
            scores["garden_work_items"] += 25
        if "items of garden work" in title_blob:
            scores["garden_work_items"] += 30
        if long_desc >= 0.20 and unit_rate >= 0.15:
            scores["garden_work_items"] += 10

        # General Notes
        if any(
            term in header_blob or term in title_blob
            for term in ["note", "notes", "general notes"]
        ):
            scores["general_notes"] += 30
        if unit_rate > 0:
            scores["general_notes"] -= 25

        # Testing Rates
        if "testing" in keyword_blob or "testing" in title_blob:
            scores["testing_rates"] += 35

        # Unknown — penalize everything else slightly so we prefer specific types
        scores["unknown"] = -5.0

        return scores

    def choose_prediction(
        self, scores: Dict[str, float]
    ) -> tuple[str, float]:
        """Pick the highest-scoring table type and normalize confidence."""
        if not scores:
            return "unknown", 0.0

        best_type = max(scores, key=lambda k: scores[k])
        best_score = scores[best_type]

        # Convert raw score to 0-1 confidence
        # Scores can range from roughly -50 to +120
        confidence = min(max((best_score + 20) / 120.0, 0.0), 1.0)

        if best_type == "unknown" or best_score < 10:
            return "unknown", max(confidence, 0.0)

        return best_type, round(confidence, 4)
