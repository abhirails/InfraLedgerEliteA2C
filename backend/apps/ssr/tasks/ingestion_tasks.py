"""
apps/ssr/tasks/ingestion_tasks.py

Celery SSR ingestion pipeline.

Fixes:
- select_for_update only inside transaction.atomic()
- long Excel/PDF processing outside DB locks
- validates tenant ownership
- stores SSRSheet metadata
- creates SSRItemStaging rows from parsed data
- fails task if workbook parsing fails
"""

import logging
import os
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional, Tuple

from celery import shared_task
from django.db import transaction
from django.utils import timezone

from apps.core.sanitization import clean_text as _clean, to_decimal as _decimal

from apps.ssr.models import (
    SSRSourceFile,
    SSRIngestionTask,
    SSRSheet,
    SSRMarkdownPage,
    SSRItemStaging,
)

logger = logging.getLogger(__name__)


# Utilities removed in favor of apps.core.sanitization


def _field_by_keywords(row_data: Dict[str, Any], keywords: Tuple[str, ...]) -> Optional[Any]:
    for key, value in row_data.items():
        if key.endswith("__display"):
            continue
        k = key.lower()
        if any(word in k for word in keywords):
            if _clean(value):
                return value

    # display fallback
    for key, value in row_data.items():
        if not key.endswith("__display"):
            continue
        k = key.lower()
        if any(word in k for word in keywords):
            if _clean(value):
                return value

    return None


def _find_item_code(row: Dict[str, Any]) -> str:
    row_data = row.get("row_data", {})
    values = row.get("values", [])

    direct = _field_by_keywords(
        row_data,
        ("item", "item_no", "item_number", "code", "sr_no", "serial"),
    )
    if _clean(direct):
        return _clean(direct)[:100]

    import re

    for value in values[:5]:
        text = _clean(value)
        if re.match(r"^\d+(\.\d+)+[a-zA-Z]?$", text):
            return text[:100]
        if re.match(r"^[A-Za-z]{0,5}[-/]?\d+(\.\d+)*$", text):
            return text[:100]

    return ""


def _find_description(row: Dict[str, Any]) -> str:
    row_data = row.get("row_data", {})
    values = row.get("values", [])

    direct = _field_by_keywords(
        row_data,
        ("description", "particular", "item_description", "name", "work"),
    )
    if _clean(direct):
        return _clean(direct)

    # fallback: longest text cell
    text_values = [_clean(v) for v in values if _clean(v)]
    if not text_values:
        return ""

    text_values = sorted(text_values, key=len, reverse=True)
    return text_values[0]


def _find_unit(row: Dict[str, Any]) -> str:
    row_data = row.get("row_data", {})
    direct = _field_by_keywords(row_data, ("unit", "units"))
    if _clean(direct):
        return _clean(direct)[:50]

    common_units = {
        "m", "mtr", "meter", "metre", "cum", "cu.m", "sqm", "sq.m",
        "nos", "no", "kg", "mt", "tonne", "day", "hr", "litre", "ltr",
    }

    for value in row.get("values", []):
        text = _clean(value).lower()
        if text in common_units:
            return _clean(value)[:50]

    return ""


def _find_rate(row: Dict[str, Any]) -> Optional[Decimal]:
    row_data = row.get("row_data", {})

    direct = _field_by_keywords(
        row_data,
        ("rate", "completed", "amount", "cost", "labour", "material", "machinery"),
    )
    val = _decimal(direct)
    if val is not None:
        return val

    # fallback: rightmost numeric value
    nums = []
    for value in row.get("values", []):
        dec = _decimal(value)
        if dec is not None:
            nums.append(dec)

    if nums:
        return nums[-1]

    return None


def _confidence(item_code: str, description: str, unit: str, rate: Optional[Decimal]) -> float:
    score = 0.0
    if item_code:
        score += 0.25
    if len(description) >= 20:
        score += 0.35
    elif description:
        score += 0.15
    if unit:
        score += 0.15
    if rate is not None:
        score += 0.25
    return min(score, 1.0)


def _log(task_id: int, message: str, level: str = "INFO"):
    from apps.ssr.models import SSRIngestionTask
    from django.utils import timezone
    
    timestamp = timezone.now().strftime("%H:%M:%S.%f")[:-3]
    entry = {
        "timestamp": timestamp,
        "level": level,
        "message": message
    }
    
    # Use select_for_update to avoid race conditions
    with transaction.atomic():
        try:
            task = SSRIngestionTask.objects.select_for_update().get(id=task_id)
            logs = list(task.logs or [])
            logs.append(entry)
            task.logs = logs
            task.save(update_fields=["logs"])
        except Exception:
            pass # Don't crash the task because of logging
    
    logger.info(f"[{level}] Task {task_id}: {message}")


@shared_task(
    bind=True,
    queue="ingestion",
    max_retries=3,
    soft_time_limit=1200,
    time_limit=1320,
)
def process_ssr_upload(self, source_file_id: int, task_id: int):
    """
    Master task for Excel/PDF SSR ingestion.
    """
    try:
        # Atomic check for state and existence
        with transaction.atomic():
            source_file = (
                SSRSourceFile.objects.select_for_update()
                .filter(id=source_file_id)
                .first()
            )
            task = (
                SSRIngestionTask.objects.select_for_update()
                .filter(id=task_id)
                .first()
            )

            if source_file is None or task is None:
                logger.error(
                    "Stale ingestion job ignored: source_file_id=%s task_id=%s",
                    source_file_id,
                    task_id,
                )
                return {
                    "success": False,
                    "stale": True,
                    "message": "Source file or ingestion task no longer exists",
                }

            if source_file.tenant_id != task.tenant_id:
                raise ValueError(
                    f"Tenant mismatch: source_file={source_file.tenant_id}, task={task.tenant_id}"
                )
            
            _log(task_id, f"Validating source file: {source_file.file_name} ({source_file.file_type})")

            if task.status == "completed":
                _log(task_id, "Task already marked as completed. Skipping.")
                return {
                    "success": True,
                    "skipped": True,
                    "message": "Task already completed",
                }

            if task.status == "processing":
                _log(task_id, "Task already in processing state. Skipping.")
                return {
                    "success": True,
                    "skipped": True,
                    "message": "Task already processing",
                }

            task.status = "processing"
            task.started_at = timezone.now()
            task.error_log = []
            task.logs = [] # Reset logs
            task.save(update_fields=["status", "started_at", "error_log", "logs"])

            source_file.upload_status = "processing"
            source_file.save(update_fields=["upload_status"])

        _log(task_id, f"Transitioned to PROCESSING. Worker starting execution.")

        # Long processing: no DB row locks held.
        if source_file.file_type == "excel":
            _log(task_id, "Invoking ExcelIngestionEngine...")
            result = _process_excel(source_file, task)
        elif source_file.file_type == "pdf":
            _log(task_id, "Invoking PDFIngestionEngine...")
            result = _process_pdf(source_file, task)
        else:
            raise ValueError(f"Unsupported file type: {source_file.file_type}")

        _log(task_id, f"Engine execution completed. Syncing results to database.")

        # Short lock: mark completed.
        with transaction.atomic():
            task = (
                SSRIngestionTask.objects.select_for_update()
                .filter(id=task_id)
                .first()
            )
            source_file = (
                SSRSourceFile.objects.select_for_update()
                .filter(id=source_file_id)
                .first()
            )

            if task and source_file:
                task.status = "completed"
                task.completed_at = timezone.now()
                task.result_summary = result
                task.save(update_fields=["status", "completed_at", "result_summary"])

                source_file.upload_status = "completed"
                source_file.processed_at = timezone.now()
                source_file.save(update_fields=["upload_status", "processed_at"])

        _log(task_id, "Pipeline SUCCESS. All data finalized.", "SUCCESS")
        return result

    except (SSRSourceFile.DoesNotExist, SSRIngestionTask.DoesNotExist) as exc:
        logger.error("Permanent missing DB object. Not retrying: %s", exc)
        return {
            "success": False,
            "stale": True,
            "error": str(exc),
        }

    except Exception as exc:
        logger.exception("SSR upload processing failed: %s", exc)
        
        from django.core.exceptions import ValidationError
        from django.db import DataError
        
        # Check if this is a permanent data error
        is_data_error = isinstance(exc, (ValidationError, DataError, ValueError))
        error_msg = f"{exc.__class__.__name__}: {str(exc)}"

        try:
            with transaction.atomic():
                task_fail = SSRIngestionTask.objects.select_for_update().filter(id=task_id).first()
                if task_fail:
                    task_fail.status = "failed"
                    task_fail.error_log = [{"error": error_msg, "time": timezone.now().isoformat()}]
                    task_fail.completed_at = timezone.now()
                    task_fail.save(update_fields=["status", "error_log", "completed_at"])
        except Exception:
            logger.exception("Could not update ingestion task failure state")

        try:
            SSRSourceFile.objects.filter(id=source_file_id).update(upload_status="failed")
        except Exception:
            logger.exception("Could not update source file failure state")

        # NEVER retry on data validation errors or logic errors that won't change
        if is_data_error:
            _log(task_id, f"Permanent data error detected. Aborting task without retry: {error_msg}", "ERROR")
            return {"success": False, "error": error_msg, "retry": False}

        raise self.retry(exc=exc, countdown=60)


def _process_excel(source_file: SSRSourceFile, task: SSRIngestionTask) -> dict:
    from apps.ssr.services.ingestion_engine import ExcelIngestionEngine

    _log(task.id, "Initializing Excel engine components...")
    file_path = (
        source_file.file_path.path
        if hasattr(source_file.file_path, "path")
        else str(source_file.file_path)
    )

    engine = ExcelIngestionEngine(
        file_path=file_path,
        source_file_id=source_file.id,
        tenant_id=source_file.tenant_id,
    )

    _log(task.id, f"Opening workbook: {os.path.basename(file_path)}")
    result = engine.process()

    if not result.get("success"):
        _log(task.id, f"Engine reported failure: {result.get('error')}", "ERROR")
        raise RuntimeError(result.get("error", "Excel processing failed"))

    sheets = result.get("sheets", {})
    if not sheets:
        _log(task.id, "No worksheets found in the file.", "WARNING")
        raise RuntimeError("Excel processing produced no sheets")

    _log(task.id, f"Detected {len(sheets)} worksheets. Starting extraction.")

    total_items = 0
    successful_sheets = 0
    failed_sheets = 0

    for sheet_name, sheet_data in sheets.items():
        if sheet_data.get("error"):
            _log(task.id, f"Skipping sheet [{sheet_name}]: {sheet_data.get('error')}", "WARNING")
            failed_sheets += 1
            continue

        _log(task.id, f"Processing sheet [{sheet_name}]...")
        successful_sheets += 1

        sheet_obj, _ = SSRSheet.objects.update_or_create(
            tenant_id=source_file.tenant_id,
            source_file=source_file,
            sheet_name=sheet_name,
            defaults={
                "sheet_index": sheet_data.get("sheet_index", 0),
                "max_row": sheet_data.get("total_rows", 0),
                "max_column": sheet_data.get("total_columns", len(sheet_data.get("headers", []))),
                "has_merged_cells": bool(sheet_data.get("merged_cells")),
                "header_rows": sheet_data.get("header_row_indices", []),
                "data_rows": [
                    r["row_index"]
                    for r in sheet_data.get("rows", [])
                    if r.get("row_type") == "data"
                ],
                "merged_cells": sheet_data.get("merged_cells", []),
                "metadata": {
                    "headers": sheet_data.get("headers", []),
                    "row_types": sheet_data.get("row_types", {}),
                    "data_start_row": sheet_data.get("data_start_row"),
                    "data_row_count": sheet_data.get("data_row_count", 0),
                    "rows": sheet_data.get("rows", []), # Store rows for Explorer
                },
            },
        )

        extracted = _extract_staging_items(
            source_file=source_file,
            task=task,
            sheet=sheet_obj,
            sheet_data=sheet_data,
        )
        total_items += extracted
        _log(task.id, f"Sheet [{sheet_name}] finished. Extracted {extracted} items.")

    if successful_sheets == 0:
        raise RuntimeError("All Excel sheets failed during ingestion")

    _log(task.id, f"Extraction complete. Total items found: {total_items}")
    task.total_items = total_items
    task.valid_items = total_items
    task.invalid_items = 0
    task.save(update_fields=["total_items", "valid_items", "invalid_items"])

    return {
        "success": True,
        "total_sheets": result.get("total_sheets", 0),
        "successful_sheets": successful_sheets,
        "failed_sheets": failed_sheets,
        "total_items_extracted": total_items,
        "message": (
            "Workbook parsed successfully"
            if total_items > 0
            else "Workbook parsed, but no SSR-like item rows were detected"
        ),
    }


def _extract_staging_items(
    source_file: SSRSourceFile,
    task: SSRIngestionTask,
    sheet: SSRSheet,
    sheet_data: Dict[str, Any],
) -> int:
    rows = sheet_data.get("rows", [])
    staging = []

    for row in rows:
        if row.get("row_type") != "data":
            continue

        description = _find_description(row)
        rate = _find_rate(row)
        unit = _find_unit(row)
        item_code = _find_item_code(row)

        # Require meaningful row.
        if not description or len(description) < 8:
            continue

        # If no item code, create review-safe generated code.
        if not item_code:
            item_code = f"{sheet.sheet_name[:20]}-R{row.get('row_index')}"

        conf = _confidence(item_code, description, unit, rate)

        # Avoid creating junk from every text paragraph.
        if conf < 0.35:
            continue

        row_data = row.get("row_data", {})

        staging.append(
            SSRItemStaging(
                tenant_id=source_file.tenant_id,
                source_file=source_file,
                sheet=sheet,
                task=task,
                item_code=item_code[:100],
                description=description,
                unit=unit or "",
                rate=rate,
                raw_row_data=row_data,
                normalized_data={
                    "row_index": row.get("row_index"),
                    "values": row.get("values", []),
                    "headers": sheet_data.get("headers", []),
                },
                metadata_json={
                    "sheet_name": sheet.sheet_name,
                    "row_type": row.get("row_type"),
                    "confidence_reason": "dynamic_excel_extraction",
                },
                confidence=conf,
                review_status="pending" if conf < 0.80 else "reviewed",
            )
        )

    if not staging:
        return 0

    SSRItemStaging.objects.bulk_create(staging, batch_size=500)
    return len(staging)


def _process_pdf(source_file: SSRSourceFile, task: SSRIngestionTask) -> dict:
    from apps.ssr.services.ingestion_engine import PDFIngestionEngine

    _log(task.id, "Initializing PDF extraction engine...")
    file_path = (
        source_file.file_path.path
        if hasattr(source_file.file_path, "path")
        else str(source_file.file_path)
    )

    engine = PDFIngestionEngine(
        file_path=file_path,
        source_file_id=source_file.id,
        tenant_id=source_file.tenant_id,
    )

    _log(task.id, f"Opening PDF document: {os.path.basename(file_path)}")
    result = engine.process()

    if not result.get("success"):
        _log(task.id, f"PDF Engine failure: {result.get('error')}", "ERROR")
        raise RuntimeError(result.get("error", "PDF processing failed"))

    pages = result.get("pages", {})
    _log(task.id, f"Extracted {len(pages)} pages. Saving markdown snapshots.")
    
    # Extract field list to avoid NameError/FieldError if model slightly differs
    model_fields = {f.name for f in SSRMarkdownPage._meta.get_fields()}

    for page_number, page_data in pages.items():
        defaults = {}
        
        # Safe mapping to existing model fields
        if "markdown_content" in model_fields:
            defaults["markdown_content"] = page_data.get("markdown", "")
        
        if "text_content" in model_fields:
            defaults["text_content"] = page_data.get("text", "")
        elif "raw_text" in model_fields:
            defaults["raw_text"] = page_data.get("text", "")
            
        if "table_data" in model_fields:
            defaults["table_data"] = page_data.get("tables", [])
        elif "tables" in model_fields:
            defaults["tables"] = page_data.get("tables", [])
            
        if "layout_data" in model_fields:
            defaults["layout_data"] = {
                "source": "pdfplumber",
                "page_number": page_number,
            }
        elif "metadata" in model_fields:
            defaults["metadata"] = {
                "source": "pdfplumber",
                "page_number": page_number,
            }
            
        if "has_table" in model_fields:
            defaults["has_table"] = bool(page_data.get("tables"))

        if "page_image" in model_fields:
            defaults["page_image"] = page_data.get("image_path")

        SSRMarkdownPage.objects.update_or_create(
            tenant_id=source_file.tenant_id,
            source_file=source_file,
            page_number=page_number,
            defaults=defaults,
        )

    _log(task.id, "Markdown snapshots saved. Extracting structured tables...")
    from apps.ssr.services.markdown_table_service import MarkdownTableExtractionService
    
    # Step 1: Extract tables from markdown content
    table_result = MarkdownTableExtractionService.extract_for_source_file(source_file)
    _log(task.id, f"Extraction complete: {table_result['tables_extracted']} tables, {table_result['rows_extracted']} rows.")

    # Step 2: Promote table rows to staging for human review
    _log(task.id, "Promoting extracted rows to staging area...")
    promoted_count = MarkdownTableExtractionService.promote_to_staging(source_file, task)
    _log(task.id, f"Staging complete: {promoted_count} items created for review.")

    return {
        "success": True,
        "total_pages": result.get("total_pages", 0),
        "pages_processed": len(pages),
        "tables_extracted": table_result["tables_extracted"],
        "rows_extracted": table_result["rows_extracted"],
        "items_staged": promoted_count,
    }


@shared_task(
    bind=True,
    queue="ingestion",
    max_retries=2,
    soft_time_limit=300,
    time_limit=330,
)
def ai_semantic_reconstruction(self, task_id: int):
    """
    Optional AI cleanup task.
    Safe placeholder so routing does not break.
    """
    logger.info("AI semantic reconstruction requested for task %s", task_id)
    return {"success": True, "task_id": task_id, "message": "AI reconstruction skipped"}


@shared_task(
    bind=True,
    queue="ingestion",
    max_retries=2,
    soft_time_limit=600,
    time_limit=660,
)
def build_file_dataset_task(self, source_file_id: int, user_id: int):
    """
    Build the file dataset from extracted tables + fingerprints.
    
    Steps:
      1. Build fingerprints for all extracted tables
      2. Group tables by predicted type
      3. Normalize and consolidate rows
      4. Mark dataset as 'ready'
    """
    from apps.ssr.models import SSRSourceFile, SSRFileDataset
    from apps.ssr.services.file_dataset_service import FileDatasetService

    logger.info(
        "Starting dataset build for source_file_id=%d user_id=%d",
        source_file_id, user_id,
    )

    try:
        source_file = SSRSourceFile.objects.get(id=source_file_id)
    except SSRSourceFile.DoesNotExist:
        logger.error("Source file %d not found for dataset build", source_file_id)
        return {"success": False, "error": "Source file not found"}

    try:
        service = FileDatasetService()
        dataset = service.build_dataset(
            source_file_id=source_file_id,
            tenant=source_file.tenant,
        )

        logger.info(
            "Dataset build complete: dataset_id=%d status=%s "
            "groups=%d rows=%d",
            dataset.id,
            dataset.status,
            dataset.total_groups,
            dataset.total_rows,
        )

        return {
            "success": dataset.status == "ready",
            "dataset_id": dataset.id,
            "status": dataset.status,
            "total_groups": dataset.total_groups,
            "total_rows": dataset.total_rows,
        }

    except Exception as exc:
        logger.exception("Dataset build failed for source_file_id=%d: %s", source_file_id, exc)

        # Mark dataset as failed if it exists
        try:
            dataset = SSRFileDataset.objects.get(source_file_id=source_file_id)
            dataset.status = "failed"
            dataset.metadata = dataset.metadata or {}
            dataset.metadata["error"] = str(exc)
            dataset.save(update_fields=["status", "metadata"])
        except Exception:
            pass

        # Don't retry on most errors — investigate manually
        if isinstance(exc, (ValueError,)):
            return {"success": False, "error": str(exc)}

        raise self.retry(exc=exc, countdown=30)
