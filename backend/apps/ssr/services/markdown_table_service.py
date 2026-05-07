from apps.ssr.models import SSRMarkdownPage, SSRExtractedTable, SSRItemStaging
from apps.ssr.services.markdown_table_extractor import extract_all_tables_from_markdown
from apps.core.sanitization import to_decimal


class MarkdownTableExtractionService:
    @staticmethod
    def extract_for_source_file(source_file):
        """
        Scan all markdown pages of a source file and extract structured tables.
        """
        pages = SSRMarkdownPage.objects.filter(
            tenant=source_file.tenant,
            source_file=source_file,
        ).order_by("page_number")

        total_tables = 0
        total_rows = 0

        for page in pages:
            markdown = page.markdown_content or ""
            tables = extract_all_tables_from_markdown(markdown)

            for idx, table in enumerate(tables, start=1):
                SSRExtractedTable.objects.update_or_create(
                    tenant=source_file.tenant,
                    source_file=source_file,
                    markdown_page=page,
                    page_number=page.page_number,
                    table_index=idx,
                    defaults={
                        "headers": table.get("headers", []),
                        "rows": table.get("rows", []),
                        "raw_markdown": table.get("raw_markdown", ""),
                        "row_count": table.get("row_count", 0),
                        "column_count": table.get("column_count", 0),
                        "confidence": table.get("confidence", 0),
                        "detected_table_type": detect_table_type(table),
                        "metadata": {
                            "extractor": "markdown_table_extractor_v1",
                        },
                    },
                )

                total_tables += 1
                total_rows += table.get("row_count", 0)

        return {
            "success": True,
            "pages_processed": pages.count(),
            "tables_extracted": total_tables,
            "rows_extracted": total_rows,
        }

    @staticmethod
    def promote_to_staging(source_file, task):
        """
        Convert extracted table rows into SSRItemStaging for human review.
        Uses dynamic header mapping to handle variable document structures.
        """
        tables = SSRExtractedTable.objects.filter(
            tenant=source_file.tenant,
            source_file=source_file,
        )

        staging_items = []
        
        # Keywords for dynamic mapping
        FIELD_MAP_KEYWORDS = {
            "item_code": ["item", "code", "no", "sr", "serial", "ref", "index"],
            "description": ["description", "particular", "name", "work", "specification", "detail"],
            "unit": ["unit", "qty", "measure", "per"],
            "rate": ["rate", "amount", "cost", "price", "completed", "value"],
        }

        for table in tables:
            # 1. Map headers to target fields
            headers = table.headers or []
            mapping = {}
            
            for field, keywords in FIELD_MAP_KEYWORDS.items():
                # Find best match in table headers
                for h in headers:
                    h_clean = str(h).lower()
                    if any(k in h_clean for k in keywords):
                        mapping[field] = h
                        break
            
            # 2. Process rows with mapped headers
            for row_index, row in enumerate(table.rows, start=1):
                item_no = row.get(mapping.get("item_code"), "")
                description = row.get(mapping.get("description"), "")
                unit = row.get(mapping.get("unit"), "")
                rate_raw = row.get(mapping.get("rate"), None)

                # Robust rate parsing using centralized utility
                rate = to_decimal(rate_raw)

                # We MUST have a description to consider this an SSR item
                if not description or len(str(description).strip()) < 5:
                    continue

                staging_items.append(
                    SSRItemStaging(
                        tenant=source_file.tenant,
                        source_file=source_file,
                        task=task,
                        page=table.markdown_page,
                        item_code=str(item_no or f"EXT-{table.page_number}-{row_index}")[:100],
                        description=str(description),
                        unit=str(unit)[:50],
                        rate=rate,
                        raw_row_data=row,
                        normalized_data={
                            "source": "markdown_table",
                            "page_number": table.page_number,
                            "table_index": table.table_index,
                            "row_index": row_index,
                            "header_mapping": mapping,
                        },
                        confidence=table.confidence,
                        review_status="pending",
                    )
                )

        if staging_items:
            SSRItemStaging.objects.bulk_create(staging_items, batch_size=500)

        return len(staging_items)


def detect_table_type(table):
    headers = " ".join(str(h) for h in table.get("headers", [])).lower()

    if "item" in headers and "rate" in headers:
        return "ssr_items"

    if "material" in headers:
        return "material_rates"

    if "labour" in headers:
        return "labour_rates"

    if "machinery" in headers:
        return "machinery_rates"

    if "consumption" in headers:
        return "consumption"

    return "unknown"
