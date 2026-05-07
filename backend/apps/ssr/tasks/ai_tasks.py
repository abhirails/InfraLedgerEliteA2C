from celery import shared_task
from django.db import transaction
import logging

from apps.ssr.models import (
    SSRSourceFile,
    SSRMarkdownPage,
    SSRTableCandidate,
    SSRNormalizedTableRow,
    SSRFileDataset,
)
from apps.ssr.services.ai_markdown_table_service import AIMarkdownTableService

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=2)
def ai_categorize_markdown_pages_task(self, source_file_id: int, user_id: int = None):
    """
    Celery task to categorize markdown pages of an SSR source file using AI.
    Creates SSRTableCandidate and SSRNormalizedTableRow objects.
    """
    try:
        source_file = SSRSourceFile.objects.get(id=source_file_id)
        
        # We need a user for AIService tracking
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user = User.objects.filter(id=user_id).first() if user_id else None

        pages = SSRMarkdownPage.objects.filter(
            source_file=source_file
        ).order_by("page_number")

        service = AIMarkdownTableService()

        total_tables = 0
        total_rows = 0

        # Optional: Get or create a dataset to link rows to
        dataset = SSRFileDataset.objects.filter(
            source_file=source_file
        ).first()

        for page in pages:
            logger.info(f"AI Analyzing Page {page.page_number} for {source_file.file_name}")
            
            # Split page into blocks if it's too large
            blocks = service.split_markdown_into_blocks(page.markdown_content)
            
            for block_index, block_markdown in enumerate(blocks):
                result = service.categorize_page(
                    markdown=block_markdown,
                    page_number=page.page_number,
                    tenant=source_file.tenant,
                    user=user
                )

                if not result.get("has_tables"):
                    continue

                with transaction.atomic():
                    for table in result.get("tables", []):
                        candidate = SSRTableCandidate.objects.create(
                            tenant=source_file.tenant,
                            source_file=source_file,
                            page=page,
                            title=table.get("title", ""),
                            category=table.get("category", ""),
                            confidence=table.get("confidence", 0),
                            detected_columns=table.get("columns", []),
                            raw_markdown_block=block_markdown,
                            ai_response=table,
                        )

                        total_tables += 1

                        rows_to_create = []
                        for index, row in enumerate(table.get("rows", [])):
                            normalized_data = row.get("normalized", {})
                            
                            # Map normalized data to standard fields if possible
                            item_no = normalized_data.get("sr_no") or normalized_data.get("item_no") or ""
                            description = normalized_data.get("item_description") or normalized_data.get("description") or ""
                            unit = normalized_data.get("unit") or ""
                            rate_val = normalized_data.get("rate")
                            
                            from apps.ssr.utils import safe_decimal
                            rate_dec = safe_decimal(rate_val)

                            rows_to_create.append(
                                SSRNormalizedTableRow(
                                    tenant=source_file.tenant,
                                    dataset=dataset, # Link to dataset if it exists
                                    source_file=source_file,
                                    table_candidate=candidate,
                                    page_number=page.page_number,
                                    table_index=total_tables,
                                    row_index=index,
                                    item_no=str(item_no)[:100],
                                    description=str(description),
                                    unit=str(unit)[:50],
                                    rate=rate_dec,
                                    row_data=normalized_data,
                                    raw_row_data={"cells": row.get("raw_cells", [])},
                                    confidence=row.get("confidence", 0),
                                )
                            )
                            total_rows += 1
                        
                        if rows_to_create:
                            SSRNormalizedTableRow.objects.bulk_create(rows_to_create)

        logger.info(f"AI Categorization complete for {source_file.file_name}: {total_tables} tables, {total_rows} rows.")
        return {
            "success": True,
            "source_file_id": source_file_id,
            "tables_created": total_tables,
            "rows_created": total_rows,
        }
    except Exception as e:
        logger.exception("AI categorization task failed")
        self.retry(exc=e)
