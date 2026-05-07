#!/usr/bin/env python3
"""
InfraLedger Elite A2C — Core Stabilization Script

Run from project root:
    python apply_core_stabilization.py

Repairs:
1. Canonical utility drift:
   - Ensures apps/core/utils.py contains canonical utility functions.
   - Rewrites apps/ssr/utils.py as a compatibility shim.

2. SSRSourceFileViewSet.process ghost-task window:
   - Moves Celery apply_async dispatch to transaction.on_commit().
   - Keeps duplicate task protection.

3. SSRItem.delete truncation:
   - Replaces broken/truncated delete() method inside SSRItem.

4. AIResilienceEngine all-models-failed behavior:
   - Converts silent return None after all fallback models fail into RuntimeError.
"""

from pathlib import Path
import re

ROOT = Path.cwd()


def backup(path: Path) -> None:
    if path.exists():
        bak = path.with_suffix(path.suffix + ".bak")
        bak.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"Backup created: {bak}")


CORE_UTILS = """\
\"\"
apps/core/utils.py

Canonical utility helpers used by ingestion, dynamic schema, SSR consolidation,
and audit-safe JSON serialization.
\"\"

from __future__ import annotations

import hashlib
import json
import re
from datetime import date, datetime, time
from decimal import Decimal, InvalidOperation
from typing import Any, Optional


def make_json_safe(value: Any) -> Any:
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
    if isinstance(value, dict):
        return {str(k): make_json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [make_json_safe(v) for v in value]
    try:
        return str(value)
    except Exception:
        return None


def make_hash(payload: Any) -> str:
    return hashlib.sha256(
        json.dumps(make_json_safe(payload), sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def safe_decimal(value: Any) -> Optional[Decimal]:
    if value is None:
        return None
    if isinstance(value, Decimal):
        return value
    if isinstance(value, (int, float)):
        try:
            return Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError):
            return None

    text = str(value).strip()
    if not text or text.lower() in {"na", "n/a", "-", "nil", "null", "none", "—", "–"}:
        return None

    text = (
        text.replace(",", "")
        .replace("₹", "")
        .replace("Rs.", "")
        .replace("Rs", "")
        .replace("INR", "")
        .strip()
    )

    match = re.search(r"-?\\d+(\\.\\d+)?", text)
    if not match:
        return None

    try:
        return Decimal(match.group(0))
    except (InvalidOperation, ValueError, TypeError):
        return None


def normalize_label(label: Any) -> str:
    text = str(label or "").strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text or "column"


def make_header_signature(headers: list[str]) -> str:
    return make_hash(sorted(normalize_label(h) for h in headers if h))


def make_row_signature(row_data: dict[str, Any], *extra: Any) -> str:
    payload = {"row": row_data}
    if extra:
        payload["extra"] = list(extra)
    return make_hash(payload)
"""


SSR_UTILS_SHIM = """\
\"\"
apps/ssr/utils.py

Backward-compatible SSR utility shim.
New code should import canonical utility helpers from apps.core.utils.
\"\"

from apps.core.utils import (
    make_hash,
    make_json_safe,
    safe_decimal,
    normalize_label,
    make_header_signature,
    make_row_signature,
)

__all__ = [
    "make_hash",
    "make_json_safe",
    "safe_decimal",
    "normalize_label",
    "make_header_signature",
    "make_row_signature",
]
"""


def ensure_core_utils() -> None:
    path = ROOT / "backend/apps/core/utils.py"
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        text = path.read_text(encoding="utf-8")
        required = ["def make_json_safe", "def make_hash", "def safe_decimal", "def normalize_label"]
        if all(token in text for token in required):
            print("OK: apps/core/utils.py already has canonical helpers")
            return
        backup(path)

    path.write_text(CORE_UTILS, encoding="utf-8")
    print("Wrote canonical apps/core/utils.py")


def rewrite_ssr_utils_shim() -> None:
    path = ROOT / "backend/apps/ssr/utils.py"
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        text = path.read_text(encoding="utf-8")
        if "from apps.core.utils import" in text and "__all__" in text:
            print("OK: apps/ssr/utils.py is already a shim")
            return
        backup(path)

    path.write_text(SSR_UTILS_SHIM, encoding="utf-8")
    print("Rewrote apps/ssr/utils.py as compatibility shim")


def fix_ssr_item_delete() -> None:
    path = ROOT / "backend/apps/ssr/models.py"
    if not path.exists():
        print("SKIP: backend/apps/ssr/models.py not found")
        return

    text = path.read_text(encoding="utf-8")

    class_idx = text.find("class SSRItem(")
    if class_idx == -1:
        print("SKIP: SSRItem class not found")
        return

    delete_idx = text.find("    def delete(self", class_idx)
    if delete_idx == -1:
        print("SKIP: SSRItem.delete() not found")
        return

    next_method = text.find("\n    def ", delete_idx + 1)
    next_class = text.find("\nclass ", delete_idx + 1)
    candidates = [i for i in [next_method, next_class] if i != -1]
    end_idx = min(candidates) if candidates else len(text)

    current_delete = text[delete_idx:end_idx]
    if (
        "Cannot delete items from" in current_delete
        and "return super().delete" in current_delete
        and '("active", "archived", "superseded"):' in current_delete
    ):
        print("OK: SSRItem.delete() already looks repaired")
        return

    replacement = """    def delete(self, *args, **kwargs):
        \"\"\"
        Prevent deletion of items in active/archived/superseded versions.
        Also prevent deletion if item is referenced by BOQ items.
        \"\"\"
        if self.version and self.version.status in ("active", "archived", "superseded"):
            raise ValidationError(
                f"Cannot delete items from {self.version.status} SSR version "
                f"'{self.version.name}'. Create a new version instead."
            )

        boq_links = getattr(self, "boq_links", None)
        if boq_links is not None and boq_links.exists():
            raise ValidationError(
                f"Cannot delete SSR item: referenced by {boq_links.count()} BOQ item(s)."
            )

        return super().delete(*args, **kwargs)

"""

    backup(path)
    new_text = text[:delete_idx] + replacement + text[end_idx:]
    path.write_text(new_text, encoding="utf-8")
    print("Repaired SSRItem.delete()")


def patch_process_on_commit() -> None:
    path = ROOT / "backend/apps/ssr/api/views.py"
    if not path.exists():
        print("SKIP: backend/apps/ssr/api/views.py not found")
        return

    text = path.read_text(encoding="utf-8")

    if "transaction.on_commit(" in text and "process_ssr_upload.apply_async" in text:
        print("OK: SSRSourceFileViewSet.process() already uses transaction.on_commit")
        return

    if "from django.db import transaction" not in text:
        marker = "from rest_framework.permissions import IsAuthenticated\n"
        if marker in text:
            text = text.replace(marker, marker + "from django.db import transaction\n", 1)
        else:
            text = "from django.db import transaction\n" + text

    method_marker = "    def process(self, request, pk=None):\n"
    method_idx = text.find(method_marker)
    if method_idx == -1:
        print("SKIP: process() method not found")
        return

    next_method = text.find("\n    @action", method_idx + 1)
    if next_method == -1:
        print("SKIP: Could not find end of process() method")
        return

    replacement = """    def process(self, request, pk=None):
        \"\"\"Trigger ingestion pipeline for an uploaded file.\"\"\"
        tenant = self.get_tenant()

        with transaction.atomic():
            source_file = SSRSourceFile.objects.select_for_update().filter(
                pk=pk,
                tenant=tenant,
            ).first()

            if not source_file:
                return error_response("Source file not found", status_code=status.HTTP_404_NOT_FOUND)

            active_task = SSRIngestionTask.objects.filter(
                tenant=tenant,
                source_file=source_file,
                status__in=["pending", "processing"],
            ).order_by("-created_at").first()

            if source_file.upload_status == "processing" or active_task:
                return error_response(
                    "File is already being processed",
                    detail={
                        "task_id": active_task.id if active_task else None,
                        "status": active_task.status if active_task else source_file.upload_status,
                    },
                    status_code=status.HTTP_409_CONFLICT,
                )

            source_file.upload_status = "processing"
            source_file.save(update_fields=["upload_status"])

            task = SSRIngestionTask.objects.create(
                tenant=tenant,
                source_file=source_file,
                task_type=source_file.file_type,
                file_name=source_file.file_name,
                status="pending",
            )

            def enqueue_ingestion():
                process_ssr_upload.apply_async(
                    args=[source_file.id, task.id],
                    queue="ingestion",
                )

            transaction.on_commit(enqueue_ingestion)

        return success_response(
            {
                "task_id": task.id,
                "status": "pending",
            },
            message="SSR ingestion pipeline queued",
            status_code=status.HTTP_202_ACCEPTED,
        )

"""

    backup(path)
    new_text = text[:method_idx] + replacement + text[next_method + 1:]
    path.write_text(new_text, encoding="utf-8")
    print("Patched SSRSourceFileViewSet.process() to enqueue on transaction commit")


def patch_ai_failure_behavior() -> None:
    path = ROOT / "backend/apps/core/ai_resilience.py"
    if not path.exists():
        print("SKIP: backend/apps/core/ai_resilience.py not found")
        return

    text = path.read_text(encoding="utf-8")

    if "All AI models failed" not in text:
        print("SKIP: Could not find all-models-failed block in ai_resilience.py")
        return

    if "All AI models failed for tenant=" in text and "raise RuntimeError" in text:
        print("OK: AIResilienceEngine already raises on all models failed")
        return

    pattern = re.compile(
        r'(logger\.error\(\s*["\']All AI models failed.*?\)\s*)return None',
        re.DOTALL,
    )

    replacement = (
        "\\1"
        "raise RuntimeError(\n"
        "            f\"All AI models failed for tenant={tenant_id} operation={operation_type}: \"\n"
        "            f\"{str(last_error)[:500] if last_error else 'unknown error'}\"\n"
        "        )"
    )

    new_text, count = pattern.subn(replacement, text, count=1)

    if count == 0:
        print("SKIP: Could not safely replace silent AI failure return")
        return

    backup(path)
    path.write_text(new_text, encoding="utf-8")
    print("Patched AIResilienceEngine to raise on all-models-failed")


def main() -> int:
    ensure_core_utils()
    rewrite_ssr_utils_shim()
    fix_ssr_item_delete()
    patch_process_on_commit()
    patch_ai_failure_behavior()

    print("\nNext checks:")
    print("  cd backend")
    print("  python manage.py check")
    print("  python manage.py test apps.ssr apps.core apps.ai_agent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
