import os
import json
import logging
from decimal import Decimal, InvalidOperation
from typing import List, Any
from pydantic import BaseModel
from .models import Document, DocumentLineItem
from apps.core.ai_resilience import get_resilience_engine

logger = logging.getLogger(__name__)

class LineItemSchema(BaseModel):
    item_code: str | None = None
    description: str
    unit: str | None = None
    quantity: Decimal | None = None
    rate: Decimal | None = None
    amount: Decimal | None = None

class LineItemList(BaseModel):
    items: List[LineItemSchema]

def rule_based_fallback(tables: List[Any]) -> List[LineItemSchema]:
    """
    Simple fallback parser that extracts items from tables using heuristics
    """
    items = []
    for table in tables:
        data = table.get("data", [])
        if not data: continue
        
        for row in data:
            if not isinstance(row, list) or len(row) < 3: continue
            
            try:
                desc = next((str(c) for c in row if len(str(c)) > 15), None)
                if not desc: continue
                
                # FIX: Robust Decimal extraction
                numbers = []
                for c in row:
                    try:
                        # Clean commas and attempt cast to Decimal
                        val = Decimal(str(c).replace(',', '').strip())
                        numbers.append(val)
                    except (ValueError, TypeError, InvalidOperation):
                        continue
                
                if len(numbers) >= 1:
                    items.append(LineItemSchema(
                        description=desc,
                        rate=numbers[-1] if len(numbers) > 0 else None,
                        quantity=numbers[-2] if len(numbers) > 1 else None
                    ))
            except Exception:
                continue
    return items

def gemini_semantic_fixer(doc_id):
    """
    Processes document tables in chunks to handle large PDFs and uses AI 
    with a rule-based fallback.
    """
    doc = Document.objects.get(id=doc_id)
    tables = doc.tables.all()
    if not tables.exists():
        return

    # 1. Convert tables to context objects
    raw_tables_context = []
    for t in tables:
        raw_tables_context.append({
            "page": t.page_number,
            "data": t.table_json
        })

    # 2. Chunking logic (process 5 pages at a time)
    CHUNK_SIZE = 5
    all_extracted_items = []
    engine = get_resilience_engine()
    
    if not doc.tenant:
        raise ValueError(f"Document {doc_id} has no tenant — cannot process without tenant context for AI quota tracking")
        
    for i in range(0, len(raw_tables_context), CHUNK_SIZE):
        chunk = raw_tables_context[i:i + CHUNK_SIZE]
        
        prompt = f"""You are an expert Civil Engineering Document Parser. 
        Clean and reconstruct this data from pages {chunk[0]['page']} to {chunk[-1]['page']}.
        Return a strict JSON object with an 'items' array.
        
        Raw Tables Data:
        {json.dumps(chunk, indent=2)}
        
        Rules:
        1. Merge broken rows.
        2. Ignore headers/footers.
        3. Extract: item_code, description, unit, quantity, rate, amount."""

        try:
            result = engine.call_and_validate(prompt, response_schema=LineItemList, tenant_id=doc.tenant.id)
            if result:
                all_extracted_items.extend(result.items)
            else:
                logger.warning(f"AI failed for chunk starting at page {chunk[0]['page']}. Using fallback.")
                all_extracted_items.extend(rule_based_fallback(chunk))
        except Exception as e:
            logger.error(f"Error processing chunk: {e}")
            all_extracted_items.extend(rule_based_fallback(chunk))

    # 3. Save Structured Items
    if not all_extracted_items:
        raise RuntimeError("Failed to extract any items from the document.")

    doc.line_items.all().delete()
    for item_data in all_extracted_items:
        DocumentLineItem.objects.create(
            document=doc,
            item_code=item_data.item_code or '',
            description=item_data.description,
            unit=item_data.unit or '',
            quantity=item_data.quantity,
            rate=item_data.rate,
            amount=item_data.amount,
            raw_row_json=item_data.model_dump() if hasattr(item_data, 'model_dump') else item_data.dict()
        )
