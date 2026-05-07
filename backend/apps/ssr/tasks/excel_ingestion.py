# backend/apps/ssr/tasks/excel_ingestion.py
"""
DEPRECATED: This module is retained ONLY to provide a redirect
for any code that may still reference process_excel_ssr.

All SSR ingestion is handled by apps.ssr.tasks.ingestion_tasks.
"""

import logging
from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=0)
def process_excel_ssr(self, source_file_id, task_id):
    """
    DEPRECATED redirect. Calls the real task.
    This exists only so any old queue messages don't silently disappear.
    """
    logger.warning(
        "process_excel_ssr is DEPRECATED. "
        "Redirecting to apps.ssr.tasks.ingestion_tasks.process_ssr_upload "
        "for source_file_id=%s task_id=%s",
        source_file_id, task_id,
    )

    # Redirect to the real task
    from apps.ssr.tasks.ingestion_tasks import process_ssr_upload
    return process_ssr_upload(source_file_id, task_id)
