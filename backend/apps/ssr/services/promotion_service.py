"""
apps/ssr/services/promotion_service.py

SSR Item Promotion Service.

Handles the transition from staging (raw extracted items) to canonical
SSR items within a governed version.

Pipeline:
  SSRItemStaging (reviewed) → SSRItem (in SSRVersion)

Key guarantees:
  1. Only 'reviewed' items can be promoted
  2. Duplicate item_code within a version is detected and skipped
  3. All promoted items inherit the version's immutability rules
  4. Audit log entries are created for every promotion
  5. Version total_items is updated atomically
  6. Tenant isolation is enforced throughout
"""

import logging
from datetime import date
from decimal import Decimal
from typing import Any, Dict, List, Optional

from django.db import transaction, IntegrityError
from django.db.models import Q, Count

from apps.ssr.models import SSRItemStaging, SSRItem, SSRVersion, SSRSourceFile
from apps.core.models import AuditLog

logger = logging.getLogger(__name__)


class PromotionError(Exception):
    """Raised when promotion fails due to business rule violation."""
    pass


class PromotionService:
    """
    Service for promoting staging items into canonical SSR versions.
    
    Usage:
        service = PromotionService()
        result = service.bulk_promote_staging_items(
            staging_ids=[1, 2, 3],
            version_id=42,
            tenant_id=1,
            user_id=7,
        )
    """

    # ── Public API ────────────────────────────────────────────────────

    def bulk_promote_staging_items(
        self,
        staging_ids: List[int],
        version_id: int,
        tenant_id: int,
        user_id: int,
    ) -> Dict[str, Any]:
        """
        Promote a list of reviewed staging items into a target SSR version.

        Returns:
            {
                "promoted": int,
                "skipped_duplicates": [...],
                "conflict_items": [...],
                "validation_errors": [...],
                "errors": [...],
            }
        """
        result = {
            "promoted": 0,
            "skipped_duplicates": [],
            "conflict_items": [],
            "validation_errors": [],
            "errors": [],
        }

        # ── Validate version ──
        try:
            version = SSRVersion.objects.get(id=version_id, tenant_id=tenant_id)
        except SSRVersion.DoesNotExist:
            raise PromotionError(
                f"SSR version {version_id} not found for tenant {tenant_id}"
            )

        if version.status not in ("draft", "under_review"):
            raise PromotionError(
                f"Cannot promote items into version with status '{version.status}'. "
                f"Only 'draft' or 'under_review' versions accept new items."
            )

        # ── Fetch staging items ──
        staging_items = list(
            SSRItemStaging.objects.filter(
                id__in=staging_ids,
                tenant_id=tenant_id,
            ).select_related("source_file", "sheet", "page")
        )

        if not staging_items:
            logger.warning("No staging items found for ids=%s tenant=%d", staging_ids, tenant_id)
            return result

        # ── Pre-flight: collect existing item_codes in version ──
        existing_codes = set(
            SSRItem.objects.filter(
                tenant_id=tenant_id,
                version=version,
            ).values_list("item_code", flat=True)
        )

        # ── Process each item ──
        items_to_create = []
        seen_codes_this_batch = set()

        for staging in staging_items:
            # Check review status
            if staging.review_status != "reviewed":
                result["validation_errors"].append({
                    "staging_id": staging.id,
                    "item_code": staging.item_code,
                    "error": f"Item has review_status='{staging.review_status}', expected 'reviewed'",
                })
                continue

            # Validate required fields
            field_errors = self._validate_staging_item(staging)
            if field_errors:
                result["validation_errors"].append({
                    "staging_id": staging.id,
                    "item_code": staging.item_code,
                    "errors": field_errors,
                })
                continue

            # Duplicate check — already in version
            if staging.item_code in existing_codes:
                result["skipped_duplicates"].append({
                    "staging_id": staging.id,
                    "item_code": staging.item_code,
                    "reason": "item_code already exists in target version",
                })
                continue

            # Duplicate check — within this batch
            if staging.item_code in seen_codes_this_batch:
                result["skipped_duplicates"].append({
                    "staging_id": staging.id,
                    "item_code": staging.item_code,
                    "reason": "duplicate item_code within this promotion batch",
                })
                continue

            seen_codes_this_batch.add(staging.item_code)

            # Build SSRItem
            item = self._staging_to_item(staging, version, user_id)
            items_to_create.append((staging, item))

        # ── Atomic bulk create ──
        if items_to_create:
            created_count = self._atomic_create(
                items_to_create=items_to_create,
                version=version,
                tenant_id=tenant_id,
                user_id=user_id,
            )
            result["promoted"] = created_count

        return result

    def get_staging_items_for_review(
        self,
        tenant_id: int,
        task_id: Optional[int] = None,
        min_confidence: float = 0.7,
    ) -> Any:
        """
        Get staging items that need review, ordered by confidence.
        
        Returns a QuerySet (not a list) so the caller can paginate.
        """
        qs = SSRItemStaging.objects.filter(
            tenant_id=tenant_id,
            review_status="pending",
            confidence__gte=min_confidence,
        ).select_related("source_file", "sheet", "page")

        if task_id:
            qs = qs.filter(task_id=task_id)

        return qs.order_by("-confidence")

    def auto_review_high_confidence(
        self,
        tenant_id: int,
        task_id: Optional[int] = None,
        confidence_threshold: float = 0.90,
    ) -> int:
        """
        Automatically mark high-confidence staging items as 'reviewed'.
        This reduces manual review burden for clean extractions.
        
        Returns the number of items auto-reviewed.
        """
        qs = SSRItemStaging.objects.filter(
            tenant_id=tenant_id,
            review_status="pending",
            confidence__gte=confidence_threshold,
        )

        if task_id:
            qs = qs.filter(task_id=task_id)

        # Additional quality gate: must have description and unit
        qs = qs.filter(
            description__isnull=False,
        ).exclude(
            description__regex=r"^\s*$",
        ).filter(
            Q(unit__isnull=False) & ~Q(unit__exact=""),
        )

        count = qs.update(review_status="reviewed")

        if count > 0:
            logger.info(
                "Auto-reviewed %d high-confidence staging items (tenant=%d, task=%s, threshold=%.2f)",
                count, tenant_id, task_id, confidence_threshold,
            )

        return count

    # ── Internal Helpers ──────────────────────────────────────────────

    def _validate_staging_item(self, staging: SSRItemStaging) -> List[str]:
        """Validate a staging item has all required fields for promotion."""
        errors = []

        if not staging.item_code or not staging.item_code.strip():
            errors.append("item_code is required")

        if not staging.description or len(staging.description.strip()) < 3:
            errors.append("description must be at least 3 characters")

        if not staging.unit or not staging.unit.strip():
            errors.append("unit is required")

        # Rate validation — allow None (some items don't have rates yet)
        if staging.rate is not None and staging.rate < 0:
            errors.append("rate cannot be negative")

        return errors

    def _staging_to_item(
        self,
        staging: SSRItemStaging,
        version: SSRVersion,
        user_id: int,
    ) -> SSRItem:
        """Convert a staging item to a canonical SSR item."""
        return SSRItem(
            tenant_id=staging.tenant_id,
            version=version,
            item_code=staging.item_code.strip()[:100],
            description=staging.description,
            unit=staging.unit.strip()[:50],
            rate=staging.rate,
            labour_rate=staging.labour_rate,
            material_rate=staging.material_rate,
            machinery_rate=staging.machinery_rate,
            category=staging.category or "",
            chapter=staging.chapter or "",
            subchapter=staging.subchapter or "",
            source_file=staging.source_file,
            sheet=staging.sheet,
            page=staging.page,
            confidence=staging.confidence,
            created_by_id=user_id,
            raw_row_data=staging.raw_row_data or {},
            normalized_data=staging.normalized_data or {},
            metadata_json={
                **(staging.metadata_json or {}),
                "promoted_from_staging_id": staging.id,
                "promoted_by_user_id": user_id,
                "original_confidence": staging.confidence,
                "ai_corrections": staging.ai_corrections or {},
            },
            is_validated=True,
            validation_errors=[],
        )

    def _atomic_create(
        self,
        items_to_create: List[tuple],
        version: SSRVersion,
        tenant_id: int,
        user_id: int,
    ) -> int:
        """
        Atomically create SSR items, update staging status,
        update version counts, and create audit log entries.
        """
        created_count = 0
        staging_ids = []

        with transaction.atomic():
            # Lock the version to prevent concurrent promotions
            version = SSRVersion.objects.select_for_update().get(pk=version.pk)

            ssr_items = []
            for staging, item in items_to_create:
                ssr_items.append(item)
                staging_ids.append(staging.id)

            # Bulk create SSR items
            try:
                SSRItem.objects.bulk_create(ssr_items, batch_size=500)
                created_count = len(ssr_items)
            except IntegrityError as exc:
                logger.error(
                    "Bulk create integrity error during promotion: %s", exc
                )
                # Fallback: create one by one
                created_count = 0
                for staging, item in items_to_create:
                    try:
                        with transaction.atomic():
                            item.save()
                            created_count += 1
                    except IntegrityError:
                        logger.warning("Skipped duplicate item_code: %s", item.item_code)

            # Update staging statuses to 'promoted'
            if created_count > 0:
                updated = SSRItemStaging.objects.filter(
                    id__in=staging_ids[:created_count],
                    tenant_id=tenant_id,
                ).update(review_status="promoted")

                logger.info(
                    "Updated %d staging items to 'promoted' status", updated
                )

            # Update version total_items
            version.total_items = SSRItem.objects.filter(
                version=version
            ).count()
            version.save(update_fields=["total_items", "updated_at"])

            # Create audit log entries
            self._create_audit_entries(
                tenant_id=tenant_id,
                user_id=user_id,
                version=version,
                count=created_count,
                staging_ids=staging_ids[:created_count],
            )

        return created_count

    def _create_audit_entries(
        self,
        tenant_id: int,
        user_id: int,
        version: SSRVersion,
        count: int,
        staging_ids: List[int],
    ) -> None:
        """Create audit log entries for the promotion action."""
        from django.contrib.contenttypes.models import ContentType

        try:
            version_ct = ContentType.objects.get_for_model(SSRVersion)

            AuditLog.objects.create(
                tenant_id=tenant_id,
                user_id=user_id,
                content_type=version_ct,
                object_id=str(version.id),
                object_repr=f"SSR Version: {version.name}",
                action="promote",
                action_details=(
                    f"Promoted {count} items from staging into "
                    f"SSR version '{version.name}' (v{version.version_number})"
                ),
                metadata={
                    "version_id": version.id,
                    "version_name": version.name,
                    "items_promoted": count,
                    "staging_ids": staging_ids,
                },
            )
        except Exception as exc:
            logger.error("Failed to create audit log for promotion: %s", exc)
            # Non-fatal — don't rollback the promotion


# ── Module-level convenience ──

_service = PromotionService()


def get_promotion_service() -> PromotionService:
    """Return the singleton promotion service instance."""
    return _service
