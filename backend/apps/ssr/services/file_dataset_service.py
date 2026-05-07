import logging
import re
from typing import Any, Dict, List, Optional, Tuple

from django.db import transaction

from apps.ssr.models import (
    SSRSourceFile,
    SSRExtractedTable,
    SSRFileDataset,
    SSRTableGroup,
    SSRNormalizedTableRow,
    SSRTableFingerprint,
)

from apps.ssr.services.unified_schema_service import (
    make_json_safe,
    safe_decimal,
    normalize_label,
    make_row_signature,
    calculate_table_similarity,
    infer_schema,
    is_probable_header_row,
    _clean_cell,
)

from apps.ssr.services.table_fingerprint_service import TableFingerprintService

logger = logging.getLogger(__name__)

AUTO_MERGE_SIMILARITY = 0.85
REVIEW_MERGE_SIMILARITY = 0.65


def _make_generic_columns(max_cols: int) -> List[str]:
    return [f"col_{i + 1}" for i in range(max_cols)]


def _safe_column_name(value: Any, index: int) -> str:
    text = _clean_cell(value).lower()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    if not text:
        return f"col_{index + 1}"
    return text[:64]


def _normalize_pdf_rows_preserve_data(raw_rows: List[List[Any]]) -> Tuple[List[str], List[Dict[str, Any]]]:
    """
    Safe PDF normalization:
    - Do not blindly promote first row to header.
    - If header confidence is low, use generic columns.
    - Preserve every row.
    """
    rows = []
    for row in raw_rows:
        if isinstance(row, dict):
            cells = list(row.values())
        else:
            cells = list(row or [])

        if any(_clean_cell(c) for c in cells):
            rows.append(cells)

    if not rows:
        return [], []

    max_cols = max(len(r) for r in rows)

    first_row = rows[0]
    first_row_is_header = is_probable_header_row(first_row)

    if first_row_is_header:
        columns = [_safe_column_name(c, i) for i, c in enumerate(first_row)]
        data_rows = rows[1:]
    else:
        columns = _make_generic_columns(max_cols)
        data_rows = rows

    normalized = []

    for row_index, row in enumerate(data_rows):
        record = {}

        for i in range(max_cols):
            key = columns[i] if i < len(columns) else f"col_{i + 1}"
            record[key] = _clean_cell(row[i]) if i < len(row) else ""

        # Always preserve original raw row
        record["_row_index"] = row_index
        record["_raw_cells"] = [_clean_cell(c) for c in row]

        normalized.append(record)

    return columns, normalized


def _is_garden_ssr_item_row(cells: List[Any]) -> bool:
    cells = [_clean_cell(c) for c in cells]
    if len(cells) < 4:
        return False

    first = cells[0]
    second = cells[1]

    return bool(re.fullmatch(r"\d+", first)) and len(second) > 3


def _map_garden_ssr_row(cells: List[Any]) -> Dict[str, Any]:
    cells = [_clean_cell(c) for c in cells]

    return {
        "sr_no": cells[0] if len(cells) > 0 else "",
        "item_description": cells[1] if len(cells) > 1 else "",
        "size": cells[2] if len(cells) > 2 else "",
        "height_or_spacing": cells[3] if len(cells) > 3 else "",
        "rate": cells[4] if len(cells) > 4 else "",
        "source": cells[5] if len(cells) > 5 else "",
        "_raw_cells": cells,
    }


def get_source_file_name(source_file: SSRSourceFile) -> str:
    return (
        getattr(source_file, "file_name", None)
        or getattr(source_file, "version_name", None)
        or f"Source File {source_file.id}"
    )


def set_source_status(source_file: SSRSourceFile, status_value: str) -> None:
    if hasattr(source_file, "upload_status"):
        source_file.upload_status = status_value
        source_file.save(update_fields=["upload_status"])
        return

    if hasattr(source_file, "status"):
        source_file.status = status_value
        source_file.save(update_fields=["status"])
        return


def get_table_matrix(ext_table: SSRExtractedTable) -> List[List[Any]]:
    raw_table_data = getattr(ext_table, "raw_table_data", None)

    if raw_table_data and isinstance(raw_table_data, list):
        return raw_table_data

    headers = getattr(ext_table, "headers", None) or []
    rows = getattr(ext_table, "rows", None) or []

    matrix = []

    if headers:
        matrix.append(headers)

    for row in rows:
        if isinstance(row, dict):
            if headers:
                matrix.append([row.get(header, "") for header in headers])
            else:
                matrix.append(list(row.values()))
        elif isinstance(row, list):
            matrix.append(row)

    return matrix


class FileDatasetService:
    """
    Builds dataset using fingerprint-first consolidation.

    Flow:
    1. Build table fingerprints.
    2. Group only same predicted_type.
    3. Merge by schema similarity only inside same predicted_type.
    4. Normalize rows.
    """

    def build_dataset(self, source_file_id: int, tenant=None, user=None) -> SSRFileDataset:
        source_file = SSRSourceFile.objects.get(id=source_file_id)

        if tenant is None:
            tenant = source_file.tenant

        set_source_status(source_file, "processing")

        # Phase 1: build fingerprints outside final grouping logic.
        fingerprint_service = TableFingerprintService()
        fingerprint_result = fingerprint_service.build_for_source_file(source_file)

        with transaction.atomic():
            old_datasets = SSRFileDataset.objects.filter(
                tenant=tenant,
                source_file=source_file,
            )

            for old_dataset in old_datasets:
                SSRNormalizedTableRow.objects.filter(dataset=old_dataset).delete()
                SSRTableGroup.objects.filter(dataset=old_dataset).delete()

            old_datasets.delete()

            dataset = SSRFileDataset.objects.create(
                tenant=tenant,
                source_file=source_file,
                name=f"Dataset for {get_source_file_name(source_file)}",
                status="processing",
                metadata=make_json_safe({
                    "fingerprint_result": fingerprint_result,
                }),
            )

            fingerprints = list(
                SSRTableFingerprint.objects.select_related("extracted_table")
                .filter(
                    tenant=tenant,
                    source_file=source_file,
                )
                .order_by("page_number", "table_index")
            )

            if not fingerprints:
                dataset.status = "failed"
                dataset.metadata = make_json_safe({
                    "error": "No table fingerprints found.",
                    "fingerprint_result": fingerprint_result,
                })
                dataset.save(update_fields=["status", "metadata"])
                set_source_status(source_file, "failed")
                return dataset

            group_infos = self._group_fingerprints(
                dataset=dataset,
                tenant=tenant,
                source_file=source_file,
                fingerprints=fingerprints,
            )

            for group_info in group_infos:
                self._create_rows_for_group(
                    dataset=dataset,
                    tenant=tenant,
                    source_file=source_file,
                    group_info=group_info,
                )

            self._update_counts(dataset)

            # ── NEW: Auto-promote 'ssr_items' group to staging ──
            self._promote_ssr_items_to_staging(dataset, tenant, user)

            dataset.status = "ready"

            update_fields = ["status", "metadata"]
            dataset_fields = {f.name for f in SSRFileDataset._meta.fields}
            if "updated_at" in dataset_fields:
                update_fields.append("updated_at")

            dataset.save(update_fields=update_fields)

        set_source_status(source_file, "completed")
        return dataset

    def _group_fingerprints(
        self,
        dataset: SSRFileDataset,
        tenant,
        source_file: SSRSourceFile,
        fingerprints: List[SSRTableFingerprint],
    ) -> List[Dict[str, Any]]:
        groups: List[Dict[str, Any]] = []

        for fingerprint in fingerprints:
            table_type = fingerprint.predicted_type or "unknown"

            schema = self._schema_from_fingerprint(fingerprint)

            matched_group = None
            best_similarity = 0.0

            for group_info in groups:
                # Critical: never merge different predicted table types.
                if group_info["table_type"] != table_type:
                    continue

                similarity = calculate_table_similarity(
                    schema,
                    group_info["canonical_schema"],
                )

                if similarity > best_similarity:
                    best_similarity = similarity

                if similarity >= AUTO_MERGE_SIMILARITY:
                    matched_group = group_info
                    break

            if matched_group:
                matched_group["fingerprints"].append(fingerprint)
                self._merge_schema(matched_group["canonical_schema"], schema)
                self._append_source_table_id(
                    matched_group["table_group"],
                    fingerprint.extracted_table,
                )
                continue

            table_group = self._create_group(
                dataset=dataset,
                tenant=tenant,
                source_file=source_file,
                fingerprint=fingerprint,
                schema=schema,
                best_similarity=best_similarity,
            )

            groups.append({
                "table_type": table_type,
                "table_group": table_group,
                "canonical_schema": schema,
                "fingerprints": [fingerprint],
            })

        return groups

    def _schema_from_fingerprint(self, fingerprint: SSRTableFingerprint) -> Dict[str, Any]:
        columns = []

        headers = fingerprint.normalized_headers or []
        data_types = fingerprint.data_types or []
        promoted_fields = fingerprint.promoted_fields or []

        for index, header in enumerate(headers):
            promoted = None

            for field in promoted_fields:
                if field in header or header in field:
                    promoted = field
                    break

            columns.append({
                "key": f"col_{index + 1:03d}",
                "label": header,
                "normalized_label": normalize_label(header),
                "data_type": data_types[index] if index < len(data_types) else "unknown",
                "promoted": promoted,
            })

        return {
            "columns": columns,
            "normalized_header_map": {
                col["key"]: col["key"]
                for col in columns
            },
        }

    def _create_group(
        self,
        dataset: SSRFileDataset,
        tenant,
        source_file: SSRSourceFile,
        fingerprint: SSRTableFingerprint,
        schema: Dict[str, Any],
        best_similarity: float,
    ) -> SSRTableGroup:
        table_type = fingerprint.predicted_type or "unknown"
        
        # Ensure unique group_key within dataset to satisfy unique_together constraint
        group_key = table_type
        suffix = 2
        while SSRTableGroup.objects.filter(tenant=tenant, dataset=dataset, group_key=group_key).exists():
            group_key = f"{table_type}_{suffix}"
            suffix += 1

        display_name = group_key.replace("_", " ").title()
        field_names = {f.name for f in SSRTableGroup._meta.fields}

        kwargs = {
            "tenant": tenant,
            "dataset": dataset,
        }

        if "source_file" in field_names:
            kwargs["source_file"] = source_file

        if "group_key" in field_names:
            kwargs["group_key"] = group_key

        if "group_type" in field_names:
            kwargs["group_type"] = table_type

        if "display_name" in field_names:
            kwargs["display_name"] = display_name

        if "name" in field_names:
            kwargs["name"] = display_name

        if "detected_table_type" in field_names:
            kwargs["detected_table_type"] = table_type

        if "canonical_headers" in field_names:
            kwargs["canonical_headers"] = make_json_safe(fingerprint.normalized_headers)

        if "schema_catalog" in field_names:
            kwargs["schema_catalog"] = make_json_safe(schema)

        if "header_signature" in field_names:
            kwargs["header_signature"] = str(fingerprint.id)

        if "confidence" in field_names:
            kwargs["confidence"] = fingerprint.confidence

        if "classification_reason" in field_names:
            kwargs["classification_reason"] = (
                f"fingerprint={fingerprint.id}; type={table_type}; "
                f"confidence={fingerprint.confidence}; best_similarity={best_similarity}"
            )

        if "source_table_ids" in field_names:
            kwargs["source_table_ids"] = [str(fingerprint.extracted_table_id)]

        if "metadata" in field_names:
            kwargs["metadata"] = make_json_safe({
                "fingerprint_id": str(fingerprint.id),
                "predicted_type": table_type,
                "confidence": fingerprint.confidence,
                "needs_review": fingerprint.needs_review,
                "scores": fingerprint.scores,
                "row_shape": fingerprint.row_shape,
                "best_similarity": best_similarity,
                "source_table_ids": [str(fingerprint.extracted_table_id)],
                "grouping_method": "fingerprint_first_v1",
            })

        return SSRTableGroup.objects.create(**kwargs)

    def _append_source_table_id(
        self,
        table_group: SSRTableGroup,
        ext_table: SSRExtractedTable,
    ) -> None:
        field_names = {f.name for f in SSRTableGroup._meta.fields}

        if "source_table_ids" in field_names:
            current = table_group.source_table_ids or []
            current.append(str(ext_table.id))
            table_group.source_table_ids = list(dict.fromkeys(current))
            table_group.save(update_fields=["source_table_ids"])
            return

        if "metadata" in field_names:
            metadata = table_group.metadata or {}
            ids = metadata.get("source_table_ids", [])
            ids.append(str(ext_table.id))
            metadata["source_table_ids"] = list(dict.fromkeys(ids))
            table_group.metadata = make_json_safe(metadata)
            table_group.save(update_fields=["metadata"])

    def _merge_schema(self, canonical_schema: Dict[str, Any], new_schema: Dict[str, Any]) -> None:
        existing_cols = canonical_schema.get("columns", [])
        existing = {c.get("normalized_label") for c in existing_cols}

        for col in new_schema.get("columns", []):
            if col.get("normalized_label") not in existing:
                existing_cols.append(col)
                existing.add(col.get("normalized_label"))

        canonical_schema["columns"] = existing_cols

    def _create_rows_for_group(
        self,
        dataset: SSRFileDataset,
        tenant,
        source_file: SSRSourceFile,
        group_info: Dict[str, Any],
    ) -> None:
        table_group = group_info["table_group"]
        canonical_schema = group_info["canonical_schema"]
        rows_to_create = []

        for fingerprint in group_info["fingerprints"]:
            ext_table = fingerprint.extracted_table
            matrix = get_table_matrix(ext_table)

            headers, data_rows = self._rows_from_matrix(
                matrix, 
                is_pdf=(source_file.file_type == "pdf")
            )

            for row_index, raw_row in enumerate(data_rows, start=1):
                # Handle garden SSR item rows with specific mapping
                if _is_garden_ssr_item_row(raw_row.get("_raw_cells", [])):
                    row_data = _map_garden_ssr_row(raw_row.get("_raw_cells", []))
                    promoted = {
                        "item_no": row_data["sr_no"],
                        "description": row_data["item_description"],
                        "rate": row_data["rate"],
                    }
                else:
                    row_data, promoted = self._normalize_row(
                        raw_row=raw_row,
                        schema=canonical_schema,
                    )

                row_data["_classification"] = make_json_safe({
                    "fingerprint_id": str(fingerprint.id),
                    "predicted_type": fingerprint.predicted_type,
                    "confidence": fingerprint.confidence,
                    "needs_review": fingerprint.needs_review,
                    "page_number": fingerprint.page_number,
                    "table_index": fingerprint.table_index,
                    "source_table_id": str(ext_table.id),
                })

                row_signature = make_row_signature(
                    row_data,
                    fingerprint.page_number,
                    fingerprint.table_index,
                    row_index,
                )

                rows_to_create.append(
                    self._build_row_instance(
                        tenant=tenant,
                        dataset=dataset,
                        source_file=source_file,
                        table_group=table_group,
                        ext_table=ext_table,
                        page_number=fingerprint.page_number,
                        table_index=fingerprint.table_index,
                        row_index=row_index,
                        row_data=row_data,
                        raw_row=raw_row,
                        promoted=promoted,
                        row_signature=row_signature,
                        confidence=fingerprint.confidence,
                    )
                )

        if rows_to_create:
            unique = {}

            for row in rows_to_create:
                key = (
                    getattr(row, "row_hash", None)
                    or getattr(row, "row_signature", None)
                    or f"{getattr(row, 'source_page_number', 0)}-{getattr(row, 'source_table_index', 0)}-{getattr(row, 'source_row_index', 0)}"
                )
                unique[key] = row

            SSRNormalizedTableRow.objects.bulk_create(
                list(unique.values()),
                batch_size=500,
                ignore_conflicts=True,
            )

    def _rows_from_matrix(self, matrix: List[List[Any]], is_pdf: bool = False) -> Tuple[List[str], List[Dict[str, Any]]]:
        if not matrix:
            return [], []

        if is_pdf:
            return _normalize_pdf_rows_preserve_data(matrix)

        headers = [str(v or "").strip() or f"Column {i + 1}" for i, v in enumerate(matrix[0])]
        rows = []

        for row in matrix[1:]:
            row_dict = {}

            for idx, header in enumerate(headers):
                value = row[idx] if idx < len(row) else ""
                value = "" if value is None else str(value).strip()

                row_dict[f"col_{idx + 1:03d}"] = value
                row_dict[normalize_label(header)] = value

            rows.append(row_dict)

        return headers, rows

    def _normalize_row(
        self,
        raw_row: Dict[str, Any],
        schema: Dict[str, Any],
    ) -> tuple[Dict[str, Any], Dict[str, Any]]:
        """Map raw row cells to canonical schema keys + extract promoted fields."""
        row_data = {}
        promoted = {}

        for col in schema.get("columns", []):
            key = col["key"]
            label = col.get("label", "")
            normalized_label = normalize_label(label)

            # Try multiple lookup strategies for the value
            value = (
                raw_row.get(key)
                or raw_row.get(label)
                or raw_row.get(normalized_label)
                or raw_row.get(label.lower())
                or ""
            )

            # Store under canonical key
            row_data[key] = value

            # Also store under normalized label for easy access
            row_data[normalized_label] = value

            # Extract promoted fields (item_no, description, unit, rate, etc.)
            promoted_field = col.get("promoted")
            if promoted_field and value:
                if promoted_field in ("rate", "quantity"):
                    from apps.ssr.utils import safe_decimal
                    promoted[promoted_field] = safe_decimal(value)
                else:
                    promoted[promoted_field] = str(value).strip()

        return row_data, promoted

    def _build_row_instance(
        self,
        tenant,
        dataset: SSRFileDataset,
        source_file: SSRSourceFile,
        table_group: SSRTableGroup,
        ext_table: SSRExtractedTable,
        page_number: int,
        table_index: int,
        row_index: int,
        row_data: Dict[str, Any],
        raw_row: Dict[str, Any],
        promoted: Dict[str, Any],
        row_signature: str,
        confidence: float,
    ) -> SSRNormalizedTableRow:
        """Build a single SSRNormalizedTableRow instance from processed data."""

        from apps.ssr.utils import safe_decimal, make_hash, make_json_safe

        # Build row_hash for deduplication
        row_hash = make_hash({
            "data": make_json_safe(row_data),
            "page": page_number,
            "table": table_index,
            "row": row_index,
        })

        return SSRNormalizedTableRow(
            tenant_id=tenant.id if hasattr(tenant, 'id') else tenant,
            dataset=dataset,
            source_file=source_file,
            table_group=table_group,
            extracted_table=ext_table,
            page_number=page_number,
            table_index=table_index,
            row_index=row_index,
            row_data=make_json_safe(row_data),
            raw_row_data=make_json_safe(raw_row),
            item_no=str(promoted.get("item_no") or promoted.get("sr_no") or "")[:100],
            description=str(promoted.get("description", "")),
            unit=str(promoted.get("unit", ""))[:50],
            rate=safe_decimal(promoted.get("rate")),
            row_hash=row_hash,
            confidence=confidence,
            validation_errors=[],
        )

    def _update_counts(self, dataset: SSRFileDataset) -> None:
        """Refresh aggregate counts on the dataset after building."""
        groups = SSRTableGroup.objects.filter(dataset=dataset)
        total_groups = groups.count()
        total_rows = sum(g.row_count for g in groups)
        total_tables = sum(g.table_count for g in groups)

        dataset.total_tables = total_tables
        dataset.total_groups = total_groups
        dataset.total_rows = SSRNormalizedTableRow.objects.filter(
            dataset=dataset
        ).count()

        # Update group row counts
        for group in groups:
            group.row_count = SSRNormalizedTableRow.objects.filter(
                table_group=group
            ).count()
            group.save(update_fields=["row_count"])

        dataset.save(update_fields=[
            "total_tables", "total_groups", "total_rows",
        ])


    def _promote_ssr_items_to_staging(
        self,
        dataset: SSRFileDataset,
        tenant,
        user=None,
    ) -> int:
        """
        Identify 'ssr_items' group and promote its rows to SSRItemStaging.
        This closes the gap between raw extraction and human review queue.
        """
        from apps.ssr.models import SSRItemStaging, SSRTableGroup

        # Find the group identified as SSR items
        ssr_group = SSRTableGroup.objects.filter(
            dataset=dataset,
            group_key="ssr_items",
        ).first()

        if not ssr_group:
            logger.info("No 'ssr_items' group found for promotion in dataset %d", dataset.id)
            return 0

        rows = SSRNormalizedTableRow.objects.filter(
            dataset=dataset,
            table_group=ssr_group,
        ).select_related("source_file", "extracted_table")

        staging_items = []
        user_id = user.id if hasattr(user, "id") else user

        for row in rows:
            # We already have normalized fields in SSRNormalizedTableRow
            staging_items.append(
                SSRItemStaging(
                    tenant=tenant,
                    source_file=row.source_file,
                    # We don't have a task object here, it might be None
                    item_code=row.item_no or f"EXT-{row.page_number}-{row.row_index}",
                    description=row.description,
                    unit=row.unit,
                    rate=row.rate,
                    raw_row_data=row.raw_row_data,
                    normalized_data=row.row_data,
                    metadata_json={
                        "dataset_id": dataset.id,
                        "group_id": ssr_group.id,
                        "confidence": row.confidence,
                        "promoted_by_system": True,
                    },
                    confidence=row.confidence,
                    review_status="pending",
                )
            )

        if staging_items:
            SSRItemStaging.objects.bulk_create(staging_items, batch_size=500)
            logger.info(
                "Promoted %d rows from 'ssr_items' group to staging (dataset %d)",
                len(staging_items), dataset.id,
            )

        return len(staging_items)


class FileDatasetBuildService:
    @classmethod
    def build_for_source_file(cls, source_file: SSRSourceFile, user=None):
        service = FileDatasetService()
        return service.build_dataset(
            source_file_id=source_file.id,
            tenant=source_file.tenant,
            user=user,
        )
