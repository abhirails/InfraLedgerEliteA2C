# backend/apps/documents/services/pdf_extraction_service.py
import pdfplumber
import logging
from apps.documents.models import PDFExtractedPage, PDFExtractedTable, PDFExtractedRow
from apps.ssr.services.unified_schema_service import make_hash

logger = logging.getLogger(__name__)

class PDFExtractionService:
    def extract(self, document) -> bool:
        try:
            PDFExtractedRow.objects.filter(document=document).delete()
            PDFExtractedTable.objects.filter(document=document).delete()
            PDFExtractedPage.objects.filter(document=document).delete()

            file_path = document.original_file.path
            with pdfplumber.open(file_path) as pdf:
                document.page_count = len(pdf.pages)
                document.extraction_method = "pdfplumber"
                document.save(update_fields=["page_count", "extraction_method"])

                for i, page in enumerate(pdf.pages):
                    self._process_page(document, page, i + 1)
            
            return True
        except Exception as e:
            logger.error(f"PDF Extraction failed for {document.id}: {e}")
            document.status = "failed"
            document.error_message = str(e)
            document.save(update_fields=["status", "error_message"])
            return False

    def _process_page(self, document, page, page_number):
        text = page.extract_text() or ""
        
        layout_blocks = []
        try:
            words = page.extract_words()
            layout_blocks = [{"x0": w["x0"], "top": w["top"], "text": w["text"]} for w in words]
        except Exception:
            pass

        pdf_page, _ = PDFExtractedPage.objects.update_or_create(
            document=document,
            page_number=page_number,
            defaults={
                "tenant": document.tenant,
                "raw_text": text,
                "layout_blocks": layout_blocks,
                "extraction_method": "pdfplumber",
                "ocr_used": False,
                "confidence": 1.0 if text.strip() else 0.0
            }
        )

        tables = page.extract_tables()
        for t_idx, table in enumerate(tables):
            if not table or len(table) == 0:
                continue

            pdf_table, _ = PDFExtractedTable.objects.update_or_create(
                page=pdf_page,
                table_index=t_idx,
                defaults={
                    "tenant": document.tenant,
                    "document": document,
                    "extraction_method": "pdfplumber",
                    "raw_table": table,
                    "row_count": len(table),
                    "column_count": max(len(row) for row in table) if table else 0,
                    "confidence": 0.8
                }
            )

            for r_idx, row in enumerate(table):
                cleaned_row = [str(cell) if cell is not None else "" for cell in row]
                row_dict = {f"col_{c_idx}": val for c_idx, val in enumerate(cleaned_row)}
                
                row_hash = make_hash({
                    "doc": str(document.id),
                    "page": page_number,
                    "table": t_idx,
                    "row": r_idx,
                    "data": row_dict
                })
                
                PDFExtractedRow.objects.update_or_create(
                    table=pdf_table,
                    row_index=r_idx,
                    defaults={
                        "tenant": document.tenant,
                        "document": document,
                        "page": pdf_page,
                        "raw_row": row_dict,
                        "row_type": "unknown",
                        "row_hash": row_hash
                    }
                )
