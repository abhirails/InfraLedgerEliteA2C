# backend/apps/documents/tasks.py
import logging
from celery import shared_task
from celery.exceptions import Ignore
from apps.documents.models import PDFSourceDocument
from apps.documents.services.pdf_extraction_service import PDFExtractionService
from apps.ssr.services.unified_consolidation_service import UnifiedConsolidationService

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3)
def process_pdf_document(self, document_id):
    try:
        document = PDFSourceDocument.objects.get(id=document_id)
        document.status = "processing"
        document.save(update_fields=["status"])

        extractor = PDFExtractionService()
        success = extractor.extract(document)
        
        document.refresh_from_db()
        if not success or document.status == "failed":
            raise Ignore()

        UnifiedConsolidationService.consolidate_document(document)

        document.status = "completed"
        document.save(update_fields=["status"])

    except PDFSourceDocument.DoesNotExist:
        logger.error(f"Document {document_id} not found")
        raise Ignore()
    except Exception as e:
        logger.error(f"Document processing failed {document_id}: {e}")
        try:
            PDFSourceDocument.objects.filter(id=document_id).update(
                status="failed", 
                error_message=str(e)
            )
        except Exception as db_err:
            logger.error(f"Failed to update document status {document_id}: {db_err}")
        raise Ignore()

@shared_task(bind=True, max_retries=3)
def process_document_pipeline(self, document_id):
    """Alias for backward compatibility."""
    return process_pdf_document.apply_async(args=[document_id])
