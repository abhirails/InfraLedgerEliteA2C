import os
import tempfile
import logging
from celery import shared_task
from django.db import transaction
from django.conf import settings
from django.utils import timezone
import pdfplumber
from PIL import Image
import pytesseract
from apps.ssr.models import SSRSourceFile, SSRMarkdownPage, SSRIngestionTask
from apps.ssr.services.pdf_extraction import PDFExtractionService

logger = logging.getLogger(__name__)

@shared_task(bind=True, queue='ingestion')
def process_pdf_ssr(self, source_file_id, task_id):
    """
    Process PDF SSR file and convert to markdown pages
    """
    try:
        with transaction.atomic():
            task = SSRIngestionTask.objects.select_for_update().get(id=task_id)
            source_file = SSRSourceFile.objects.select_for_update().get(id=source_file_id)
            
            if task.tenant_id != source_file.tenant_id:
                raise ValueError("Tenant mismatch between task and source file")

            if task.status == 'completed':
                return {'success': True, 'skipped': True}

            task.status = 'processing'
            task.started_at = timezone.now()
            task.save()
        
        extraction_service = PDFExtractionService()
        
        # Get file path
        try:
            file_path = source_file.file_path.path
            if not os.path.exists(file_path):
                raise ValueError("Primary file_path does not exist")
        except (ValueError, AttributeError):
            file_path = source_file.original_file.path
        
        # Process PDF
        result = extraction_service.process_pdf(
            file_path, 
            source_file.tenant_id,
            source_file_id
        )
        
        # Update task status
        with transaction.atomic():
            task = SSRIngestionTask.objects.select_for_update().get(id=task_id)
            source_file = SSRSourceFile.objects.select_for_update().get(id=source_file_id)
            
            task.status = 'completed' if result['success'] else 'failed'
            task.completed_at = timezone.now()
            task.result_summary = {
                'total_pages': result.get('total_pages', 0),
                'pages_with_tables': result.get('pages_with_tables', 0),
                'average_confidence': result.get('average_confidence', 0),
                'errors': result.get('errors', [])
            }
            task.save()
            
            # Update source file
            source_file.total_pages = result.get('total_pages')
            source_file.has_ocr = result.get('used_ocr', False)
            source_file.ocr_confidence = result.get('average_confidence')
            source_file.processed_at = timezone.now()
            source_file.upload_status = 'completed' if result['success'] else 'failed'
            source_file.save()
        
        return {
            'success': result['success'],
            'task_id': task_id,
            'pages_processed': result.get('total_pages', 0),
            'errors': result.get('errors', [])
        }
        
    except Exception as e:
        logger.error(f"PDF processing failed: {str(e)}", exc_info=True)
        
        try:
            SSRIngestionTask.objects.filter(id=task_id).update(
                status="failed",
                error_log=[{"error": str(e)[:2000], "time": timezone.now().isoformat()}],
                completed_at=timezone.now(),
            )
        except Exception:
            pass
        
        if 'source_file' in locals() and source_file:
            try:
                source_file.upload_status = 'failed'
                source_file.save()
            except Exception:
                pass
        
        raise self.retry(exc=e, countdown=60, max_retries=3)
