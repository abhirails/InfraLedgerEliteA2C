"""
apps/estimator/services/boq_service.py

Standardized atomic item copying for high-concurrency environments.
"""

import logging
from django.db import transaction, IntegrityError
from django.core.exceptions import ValidationError
from apps.estimator.models import BOQItem, ProjectEstimate

logger = logging.getLogger(__name__)

class BOQService:

    @transaction.atomic
    def bulk_copy_items(self, source_estimate_id: int, target_estimate_id: int, tenant_id: int) -> dict:
        """
        Copy all BOQ items from one estimate to another atomically.
        Used for revisions and template cloning.
        """
        source = ProjectEstimate.objects.get(id=source_estimate_id, tenant_id=tenant_id)
        target = ProjectEstimate.objects.get(id=target_estimate_id, tenant_id=tenant_id)

        if target.is_locked:
            raise ValidationError("Cannot copy items into a locked estimate.")

        source_items = source.boq_items.all()
        new_items = []
        validation_errors = []

        for item in source_items:
            new_item = BOQItem(
                tenant_id=tenant_id,
                estimate=target,
                ssr_item=item.ssr_item,
                is_ssr_based=item.is_ssr_based,
                item_number=item.item_number,
                description=item.description,
                unit=item.unit,
                rate=item.rate,
                quantity=item.quantity,
                total_amount=item.total_amount,
                labour_rate=item.labour_rate,
                material_rate=item.material_rate,
                machinery_rate=item.machinery_rate,
                original_ssr_rate=item.original_ssr_rate,
                is_rate_locked=item.is_rate_locked,
                remarks=item.remarks,
                metadata=item.metadata,
            )
            
            # FIX: Pre-flight validation
            try:
                new_item.full_clean()
                new_items.append(new_item)
            except ValidationError as e:
                validation_errors.append({
                    "item_number": item.item_number,
                    "errors": e.message_dict if hasattr(e, 'message_dict') else str(e)
                })

        if validation_errors:
            logger.warning(
                "Skipping %d items due to validation failures during copy (Source: %d -> Target: %d)",
                len(validation_errors), source_estimate_id, target_estimate_id
            )

        # Batch insert
        created_count = 0
        if new_items:
            batch_size = 500
            for i in range(0, len(new_items), batch_size):
                batch = new_items[i:i+batch_size]
                try:
                    created = BOQItem.objects.bulk_create(batch)
                    created_count += len(created)
                except IntegrityError as e:
                    logger.error("Integrity error in BOQ bulk create: %s", str(e))
                    raise ValidationError("Failed to create items due to data integrity conflict.")

        return {
            "total_source": source_items.count(),
            "created": created_count,
            "skipped": len(validation_errors),
            "validation_errors": validation_errors
        }
