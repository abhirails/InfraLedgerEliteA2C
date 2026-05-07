"""
apps/ssr/services/unified_consolidation_service.py

UNIFIED consolidation service.

Replaces:
  - apps/documents/services/dynamic_consolidation_service.py
  - apps/ssr/services/canonical_consolidation_service.py

This service uses the fingerprint-first approach:
  1. Build fingerprints (classify each table)
  2. Group tables by predicted_type (NEVER merge different types)
  3. Within same type, merge by schema similarity
  4. Normalize rows using the canonical schema

Supports both:
  - SSR pipeline (SSRFileDataset + SSRTableGroup + SSRNormalizedTableRow)
  - Documents pipeline (PDFSourceDocument + DynamicCanonicalTable + DynamicCanonicalRow)
"""

import logging
from typing import Any, Dict, List, Optional

from django.db import transaction

from apps.ssr.utils import (
    make_hash,
    make_json_safe,
    safe_decimal,
    normalize_label,
)

from apps.ssr.services.unified_schema_service import (
    detect_header_rows,
    flatten_headers,
    infer_schema,
    calculate_table_similarity,
    make_header_signature,
    make_row_signature,
    infer_promoted_field,
)

logger = logging.getLogger(__name__)

AUTO_MERGE_SIMILARITY = 0.85
REVIEW_MERGE_SIMILARITY = 0.65


class UnifiedConsolidationService:
    """
    Single entry point for table consolidation.
    Works with either SSR models or Documents models.
    """

    # ── SSR Pipeline ──────────────────────────────────────────────────

    @classmethod
    @transaction.atomic
    def build_ssr_dataset(cls, dataset) -> None:
        """
        Build canonical structures for an SSRFileDataset.
        Uses the fingerprint-first approach.
        """
        from apps.ssr.models import (
            SSRFileDataset,
            SSRCanonicalTable,
            SSRHeaderGroup,
            SSRCanonicalRow,
            SSRTableFingerprint,
            SSRExtractedTable,
        )

        tenant = dataset.tenant
        source_file = dataset.source_file

        # Clean existing
        SSRCanonicalRow.objects.filter(dataset=dataset).delete()
        SSRHeaderGroup.objects.filter(dataset=dataset).delete()
        SSRCanonicalTable.objects.filter(dataset=dataset).delete()

        # Get fingerprints, ordered by position
        fingerprints = list(
            SSRTableFingerprint.objects.select_related("extracted_table")
            .filter(tenant=tenant, source_file=source_file)
            .order_by("page_number", "table_index")
        )

        if not fingerprints:
            logger.warning("No fingerprints for dataset %s", dataset.id)
            return

        # Group by predicted_type
        type_groups: Dict[str, List] = {}
        for fp in fingerprints:
            ptype = fp.predicted_type or "unknown"
            type_groups.setdefault(ptype, []).append(fp)

        all_rows = []
        seen_signatures = set()

        for table_type, fp_list in type_groups.items():
            # Get or create the canonical table for this type
            canonical_table, _ = SSRCanonicalTable.objects.get_or_create(
                tenant=tenant,
                dataset=dataset,
                table_type=table_type,
                defaults={
                    "name": table_type.replace("_", " ").title(),
                    "canonical_schema": cls._build_canonical_schema(table_type),
                    "confidence": max(fp.confidence for fp in fp_list),
                },
            )

            for fp in fp_list:
                ext_table = fp.extracted_table
                header_sig = make_header_signature(fp.normalized_headers or [])

                header_group, _ = SSRHeaderGroup.objects.get_or_create(
                    tenant=tenant,
                    dataset=dataset,
                    canonical_table=canonical_table,
                    header_signature=header_sig,
                    defaults={
                        "source_table_index": fp.table_index,
                        "header_rows": [fp.normalized_headers or []],
                        "flattened_headers": fp.normalized_headers or [],
                        "normalized_header_map": cls._build_header_map(
                            fp.normalized_headers or [], table_type
                        ),
                        "confidence": fp.confidence,
                    },
                )

                # Normalize rows
                rows = cls._normalize_ssr_rows(
                    ext_table=ext_table,
                    fingerprint=fp,
                    header_group=header_group,
                    tenant=tenant,
                    dataset=dataset,
                    canonical_table=canonical_table,
                    seen_signatures=seen_signatures,
                )
                all_rows.extend(rows)

        # Bulk insert
        if all_rows:
            SSRCanonicalRow.objects.bulk_create(
                all_rows, batch_size=500, ignore_conflicts=True
            )
            logger.info(
                "Consolidated %d canonical rows for dataset %s",
                len(all_rows), dataset.id,
            )

    # ── Documents Pipeline ────────────────────────────────────────────

    @classmethod
    def consolidate_document(cls, document) -> None:
        """
        Build canonical structures for a PDFSourceDocument (documents app).
        """
        from apps.documents.models import (
            PDFSourceDocument,
            PDFExtractedTable,
            PDFExtractedRow,
            DynamicTableSchema,
            DynamicCanonicalTable,
            DynamicHeaderGroup,
            DynamicCanonicalRow,
        )

        with transaction.atomic():
            DynamicCanonicalRow.objects.filter(document=document).delete()
            DynamicHeaderGroup.objects.filter(document=document).delete()
            DynamicCanonicalTable.objects.filter(document=document).delete()
            DynamicTableSchema.objects.filter(document=document).delete()

            tables = PDFExtractedTable.objects.filter(
                document=document
            ).order_by('page__page_number', 'table_index')

            schemas = []
            for table in tables:
                matrix = table.raw_table
                if not matrix:
                    continue

                header_detection = detect_header_rows(matrix)
                flattened = flatten_headers(matrix, header_detection["header_row_indexes"])

                data_rows = PDFExtractedRow.objects.filter(
                    table=table,
                    row_index__gte=header_detection["data_start_index"],
                )
                sample_data = [row.raw_row for row in data_rows[:10]]

                schema_result = infer_schema(flattened, sample_data)
                signature = make_header_signature(flattened)

                DynamicTableSchema.objects.update_or_create(
                    document=document,
                    schema_signature=signature,
                    defaults={
                        "tenant": document.tenant,
                        "schema_name": f"Schema - P{table.page.page_number} T{table.table_index}",
                        "column_definitions": schema_result,
                        "confidence": header_detection["confidence"],
                        "sample_rows": sample_data,
                        "source_tables": [str(table.id)],
                    },
                )

                table.inferred_schema = schema_result
                table.flattened_headers = flattened
                table.save(update_fields=["inferred_schema", "flattened_headers"])

                schemas.append({
                    "table": table,
                    "signature": signature,
                    "schema": schema_result,
                    "flattened": flattened,
                    "header_detection": header_detection,
                })

            # Group similar schemas
            canonical_map: Dict[str, Dict] = {}

            for s_data in schemas:
                matched_key = None
                for c_id, c_data in canonical_map.items():
                    # NEVER merge different detected types
                    if c_data.get("detected_type") != s_data.get("detected_type"):
                        continue
                    sim = calculate_table_similarity(
                        s_data["schema"], c_data["schema"]
                    )
                    if sim >= AUTO_MERGE_SIMILARITY:
                        matched_key = c_id
                        break

                if not matched_key:
                    canonical_table = DynamicCanonicalTable.objects.create(
                        tenant=document.tenant,
                        document=document,
                        name=f"Table Group {len(canonical_map) + 1}",
                        table_type="dynamic",
                        schema_signature=s_data["signature"],
                        canonical_schema=s_data["schema"],
                        confidence=s_data["header_detection"]["confidence"],
                        source_table_ids=[str(s_data["table"].id)],
                    )
                    canonical_map[canonical_table.id] = {
                        **s_data,
                        "detected_type": "dynamic",
                    }
                    matched_key = canonical_table.id
                else:
                    canonical_table = DynamicCanonicalTable.objects.get(id=matched_key)
                    existing_schema = canonical_map[matched_key]["schema"]
                    merged_columns = existing_schema.get("columns", [])
                    for new_col in s_data["schema"].get("columns", []):
                        if not any(
                            c["normalized_label"] == new_col["normalized_label"]
                            for c in merged_columns
                        ):
                            merged_columns.append(new_col)
                    canonical_table.canonical_schema["columns"] = merged_columns
                    if canonical_table.source_table_ids is None:
                        canonical_table.source_table_ids = []
                    canonical_table.source_table_ids.append(str(s_data["table"].id))
                    canonical_table.save(
                        update_fields=["canonical_schema", "source_table_ids"]
                    )

                header_group, _ = DynamicHeaderGroup.objects.get_or_create(
                    canonical_table=canonical_table,
                    header_signature=s_data["signature"],
                    defaults={
                        "tenant": document.tenant,
                        "document": document,
                        "source_page_number": s_data["table"].page.page_number,
                        "source_table_index": s_data["table"].table_index,
                        "header_rows": [
                            s_data["table"].raw_table[i]
                            for i in s_data["header_detection"]["header_row_indexes"]
                            if i < len(s_data["table"].raw_table)
                        ],
                        "flattened_headers": s_data["flattened"],
                        "normalized_header_map": s_data["schema"].get(
                            "normalized_header_map", {}
                        ),
                        "confidence": s_data["header_detection"]["confidence"],
                    },
                )

                cls._process_document_rows(
                    document, canonical_table, header_group, s_data
                )

    # ── Internal Helpers ───────────────────────────────────────────────

    @staticmethod
    def _build_canonical_schema(table_type: str) -> Dict[str, Any]:
        """Return the expected schema for a known table type."""
        schemas = {
            "ssr_items": ["item_no", "description", "unit", "rate", "quantity"],
            "material_rates": ["item_no", "description", "unit", "rate"],
            "labour_rates": ["description", "unit", "rate"],
            "lead_statement": ["description", "lead_km", "no_of_trips", "rate"],
            "garden_work_items": ["item_no", "description", "unit", "rate"],
        }
        fields = schemas.get(table_type, ["data"])
        return {"fields": fields}

    @staticmethod
    def _build_header_map(headers: List[str], table_type: str) -> Dict[str, str]:
        """Map raw headers to canonical field names."""
        mapping = {}
        for h in headers:
            h_lower = str(h).lower()
            for field, keys in [
                ("item_no", ["item", "code", "no", "sr", "serial", "ref"]),
                ("description", ["description", "particular", "name", "work", "content"]),
                ("unit", ["unit", "qty", "measure", "uom"]),
                ("rate", ["rate", "amount", "cost", "price"]),
                ("quantity", ["quantity", "qty"]),
            ]:
                if any(k in h_lower for k in keys):
                    mapping[h] = field
                    break
        return mapping

    @classmethod
    def _normalize_ssr_rows(
        cls,
        ext_table,
        fingerprint,
        header_group,
        tenant,
        dataset,
        canonical_table,
        seen_signatures,
    ) -> list:
        """Normalize and deduplicate rows from an extracted table."""
        from apps.ssr.models import SSRCanonicalRow

        rows = ext_table.rows or []
        headers = ext_table.headers or []
        header_map = header_group.normalized_header_map

        canonical_rows = []

        for row_idx, raw_row in enumerate(rows, start=1):
            if not isinstance(raw_row, dict):
                continue

            # Map raw row to canonical fields
            normalized = {}
            for k, v in raw_row.items():
                canonical_key = header_map.get(k)
                if canonical_key:
                    normalized[canonical_key] = v

            # Skip empty/meaningless rows
            if not normalized.get("description") and not normalized.get("item_no"):
                continue

            # Dedup
            row_signature = make_hash({
                "data": make_json_safe(normalized),
                "page": fingerprint.page_number,
                "table": fingerprint.table_index,
                "row": row_idx,
            })

            unique_key = (tenant.id, dataset.id, canonical_table.id, row_signature)
            if unique_key in seen_signatures:
                continue
            seen_signatures.add(unique_key)

            canonical_rows.append(
                SSRCanonicalRow(
                    tenant=tenant,
                    dataset=dataset,
                    canonical_table=canonical_table,
                    header_group=header_group,
                    source_table_index=fingerprint.table_index,
                    source_row_index=row_idx,
                    item_no=str(normalized.get("item_no", ""))[:100] or None,
                    description=str(normalized.get("description", "")) or None,
                    unit=str(normalized.get("unit", ""))[:100] or None,
                    rate=safe_decimal(normalized.get("rate")),
                    quantity=safe_decimal(normalized.get("quantity")),
                    raw_row_data=make_json_safe(raw_row),
                    normalized_data=make_json_safe(normalized),
                    row_signature=row_signature,
                    row_hash=row_signature,
                )
            )

        return canonical_rows

    @classmethod
    def _process_document_rows(
        cls, document, canonical_table, header_group, schema_data
    ) -> None:
        """Process rows for the Documents pipeline."""
        from apps.documents.models import PDFExtractedRow, DynamicCanonicalRow

        table = schema_data["table"]
        schema = schema_data["schema"]
        header_detection = schema_data["header_detection"]

        rows = PDFExtractedRow.objects.filter(
            table=table,
            row_index__gte=header_detection["data_start_index"],
        )

        canonical_rows = []
        seen = set()

        for row in rows:
            normalized_row = {}
            promoted_fields = {}

            for col_def in schema.get("columns", []):
                key = col_def["key"]
                label = col_def.get("label", "")
                raw_val = row.raw_row.get(key) or row.raw_row.get(label)
                normalized_row[key] = raw_val

                if col_def.get("promoted"):
                    if col_def["data_type"] == "decimal":
                        promoted_fields[col_def["promoted"]] = safe_decimal(raw_val)
                    else:
                        promoted_fields[col_def["promoted"]] = raw_val

            row_signature = make_row_signature(
                normalized_row,
                table.page.page_number,
                table.table_index,
                row.row_index,
            )

            if row_signature in seen:
                continue
            seen.add(row_signature)

            canonical_rows.append(
                DynamicCanonicalRow(
                    tenant=document.tenant,
                    document=document,
                    canonical_table=canonical_table,
                    header_group=header_group,
                    source_page_number=table.page.page_number,
                    source_table_index=table.table_index,
                    source_row_index=row.row_index,
                    raw_row=row.raw_row,
                    normalized_row=normalized_row,
                    promoted_fields=promoted_fields,
                    row_signature=row_signature,
                    row_hash=row_signature,
                    confidence=0.8,
                )
            )

        if canonical_rows:
            DynamicCanonicalRow.objects.bulk_create(
                canonical_rows, batch_size=500, ignore_conflicts=True
            )
