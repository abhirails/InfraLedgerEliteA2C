import pdfplumber
import pytesseract
from PIL import Image
import io
import tempfile
import logging
from django.db import transaction
from django.conf import settings
from apps.ssr.models import SSRMarkdownPage

logger = logging.getLogger(__name__)

class PDFExtractionService:
    
    def process_pdf(self, file_path, tenant_id, source_file_id):
        """
        Process PDF file and extract markdown content page by page
        """
        results = {
            'success': False,
            'total_pages': 0,
            'pages_with_tables': 0,
            'average_confidence': 0,
            'used_ocr': False,
            'errors': []
        }
        
        try:
            with pdfplumber.open(file_path) as pdf:
                total_pages = len(pdf.pages)
                results['total_pages'] = total_pages
                
                confidence_sum = 0
                pages_with_tables = 0
                markdown_pages = []
                
                for page_num, page in enumerate(pdf.pages, 1):
                    try:
                        page_result = self._process_page(
                            page, page_num, tenant_id, source_file_id
                        )
                        
                        if page_result['has_table']:
                            pages_with_tables += 1
                        
                        confidence_sum += page_result.get('confidence', 0)
                        markdown_pages.append(page_result)
                        
                    except Exception as e:
                        error_msg = f"Page {page_num} processing failed: {str(e)}"
                        logger.error(error_msg)
                        results['errors'].append(error_msg)
                
                # Bulk create markdown pages
                if markdown_pages:
                    self._bulk_create_markdown_pages(markdown_pages)
                
                results['pages_with_tables'] = pages_with_tables
                results['average_confidence'] = confidence_sum / total_pages if total_pages > 0 else 0
                results['success'] = True
                
        except Exception as e:
            error_msg = f"PDF processing failed: {str(e)}"
            logger.error(error_msg)
            results['errors'].append(error_msg)
        
        return results
    
    def _process_page(self, page, page_num, tenant_id, source_file_id):
        """Process individual PDF page"""
        result = {
            'page_number': page_num,
            'confidence': 1.0,
            'has_table': False,
            'used_ocr': False
        }
        
        # Extract text using pdfplumber first
        text = page.extract_text()
        tables = page.extract_tables()
        
        # If text extraction is poor, try OCR
        if not text or len(text.strip()) < 50:
            text, confidence = self._extract_with_ocr(page)
            result['confidence'] = confidence
            result['used_ocr'] = True
        
        # Convert to markdown
        markdown_content = self._text_to_markdown(text, tables)
        
        result['markdown_content'] = markdown_content
        result['text_content'] = text
        result['layout_data'] = {
            'width': page.width,
            'height': page.height,
            'bbox': page.bbox
        }
        result['table_data'] = tables
        result['has_table'] = len(tables) > 0
        
        # Prepare for database
        result['tenant_id'] = tenant_id
        result['source_file_id'] = source_file_id
        
        return result
    
    def _extract_with_ocr(self, page):
        """Extract text from page using OCR"""
        try:
            # Convert page to image
            image = page.to_image(resolution=300)
            img_bytes = io.BytesIO()
            image.save(img_bytes, format='PNG')
            img_bytes.seek(0)
            
            # Use Tesseract OCR
            ocr_result = pytesseract.image_to_data(
                Image.open(img_bytes),
                output_type=pytesseract.Output.DICT
            )
            
            text = ' '.join([word for word in ocr_result['text'] if word.strip()])
            confidence = sum([float(conf) for conf in ocr_result['conf'] if float(conf) > 0]) / len(ocr_result['conf']) if ocr_result['conf'] else 0
            
            return text, confidence / 100.0  # Convert to 0-1 scale
            
        except Exception as e:
            logger.warning(f"OCR failed: {str(e)}")
            return "", 0.0
    
    def _text_to_markdown(self, text, tables):
        """Convert extracted text to engineering markdown format"""
        lines = text.split('\n')
        markdown_lines = []
        
        for line in lines:
            if line.strip():
                # Basic heading detection
                if line.strip().isupper() and len(line.strip()) < 100:
                    markdown_lines.append(f"## {line.strip()}")
                else:
                    markdown_lines.append(line.strip())
        
        # Add tables if any
        for i, table in enumerate(tables):
            if table and any(any(cell for cell in row) for row in table):
                markdown_lines.append(f"\n### Table {i + 1}")
                markdown_lines.append(self._table_to_markdown(table))
        
        return '\n'.join(markdown_lines)
    
    def _table_to_markdown(self, table):
        """Convert table data to markdown table format"""
        if not table or not any(any(cell for cell in row) for row in table):
            return ""
        
        # Clean table data
        cleaned_table = []
        for row in table:
            cleaned_row = [str(cell).strip() if cell else "" for cell in row]
            cleaned_table.append(cleaned_row)
        
        # Create markdown table
        lines = []
        if cleaned_table:
            # Header
            headers = cleaned_table[0]
            lines.append("| " + " | ".join(headers) + " |")
            lines.append("|" + "|".join(["---"] * len(headers)) + "|")
            
            # Rows
            for row in cleaned_table[1:]:
                if any(cell for cell in row):
                    lines.append("| " + " | ".join(row) + " |")
        
        return '\n'.join(lines)
    
    @transaction.atomic
    def _bulk_create_markdown_pages(self, pages_data):
        """Bulk create markdown pages with optimized query"""
        pages_to_create = []
        
        for data in pages_data:
            page = SSRMarkdownPage(
                tenant_id=data['tenant_id'],
                source_file_id=data['source_file_id'],
                page_number=data['page_number'],
                markdown_content=data['markdown_content'],
                text_content=data['text_content'],
                layout_data=data['layout_data'],
                table_data=data['table_data'],
                ocr_confidence=data.get('confidence', 1.0),
                has_table=data['has_table']
            )
            pages_to_create.append(page)
        
        # Create in batches
        batch_size = 50
        for i in range(0, len(pages_to_create), batch_size):
            batch = pages_to_create[i:i + batch_size]
            SSRMarkdownPage.objects.bulk_create(batch, batch_size=batch_size)
