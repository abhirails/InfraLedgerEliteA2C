from celery import shared_task
import logging

logger = logging.getLogger(__name__)


@shared_task(queue="default")
def cleanup_stale_ai_reservations():
    """Periodic task to expire stale AI cost reservations."""
    from apps.core.ai_resilience import TenantCostGuard
    count = TenantCostGuard.expire_all_stale()
    if count:
        logger.info("Cleaned up %d stale AI reservations", count)
    return count
