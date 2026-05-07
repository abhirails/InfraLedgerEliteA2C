"""
Atomic document number generation v2.

CHANGELOG v2:
  - Uses direct Python increment under select_for_update lock
  - No F() expression + refresh_from_db() race
  - Row is already locked, so direct assignment is safe and simpler
"""

from django.db import models, transaction
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)


class DocumentSequence(models.Model):
    """
    Per-tenant, per-type, per-year sequential counter.
    Row-level locked during number generation.
    """
    tenant_id = models.IntegerField()
    sequence_type = models.CharField(max_length=50)  # e.g. "tender", "mb", "ra_bill"
    year = models.IntegerField()
    last_number = models.IntegerField(default=0)

    class Meta:
        db_table = "core_document_sequence"
        unique_together = ("tenant_id", "sequence_type", "year")
        indexes = [
            models.Index(fields=["tenant_id", "sequence_type", "year"]),
        ]


from apps.core.retry import retry_on_deadlock

# Prefix configuration
SEQUENCE_PREFIXES = {
    "tender": "TENDER",
    "mb": "MB",
    "ra_bill": "RA",
    "estimate": "EST",
    "work_order": "WO",
}


@retry_on_deadlock(max_retries=5, backoff_base=0.1)
def generate_document_number(tenant_id: int, sequence_type: str) -> str:
    """
    Generate a unique, sequential document number.
    
    Under select_for_update(), the row is exclusively locked.
    Direct Python increment is both safe and avoids the F() +
    refresh_from_db() round-trip that can race.
    
    Format: {PREFIX}-{YEAR}-{NUMBER:04d}
    Example: TENDER-2026-0042
    """
    year = timezone.now().year
    prefix = SEQUENCE_PREFIXES.get(sequence_type, sequence_type.upper())

    with transaction.atomic():
        seq, _created = DocumentSequence.objects.select_for_update().get_or_create(
            tenant_id=tenant_id,
            sequence_type=sequence_type,
            year=year,
            defaults={"last_number": 0},
        )

        # Direct increment — safe because row is locked
        seq.last_number += 1
        # Use save() to ensure the incremented value is persisted
        seq.save(update_fields=["last_number"])

        # Refresh to ensure we have the committed value
        seq.refresh_from_db()
        number = f"{prefix}-{year}-{seq.last_number:04d}"

    logger.debug(
        "Generated document number: %s (tenant=%d, type=%s)",
        number, tenant_id, sequence_type,
    )
    return number
