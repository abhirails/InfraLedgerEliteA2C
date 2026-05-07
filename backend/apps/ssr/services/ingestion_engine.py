"""
apps/ssr/services/ingestion_engine.py

Universal SSR ingestion engine.

Fixes:
- Do NOT use openpyxl read_only=True because SSR needs merged cells, layout,
  multi-row headers, and Excel-like reconstruction.
- Never use cell.row / cell.column from EmptyCell.
- Use enumerate(row_idx, col_idx) safely.
- Expand merged cells.
- Preserve every sheet for SSR Explorer.
- Classify title/header/subheader/data/footer rows.
- Build schema-less JSONB-compatible output.
"""

import os
import re
import json
import hashlib
import logging
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional, Tuple

import openpyxl
from apps.core.sanitization import clean_text as _clean_text, to_decimal as _to_decimal


logger = logging.getLogger(__name__)


def compute_file_checksum(file_path: str) -> str:
    """SHA-256 checksum for idempotency."""
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


# Local utilities removed in favor of apps.core.sanitization

def _slug(value: Any, fallback: str) -> str:
    text = _clean_text(value).lower()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    return text or fallback


def _is_blank_row(values: List[Any]) -> bool:
    return all(_clean_text(v) == "" for v in values)


class ExcelIngestionEngine:
    """
    Dynamic Excel ingestion engine for SSR/DSR/CSR workbooks.

    Output shape:
    {
      success: true,
      sheets: {
        sheet_name: {
          headers: [...],
          rows: [...],
          merged_cells: [...],
          row_types: {...}
        }
      }
    }
    """

    MAX_HEADER_SCAN_ROWS = 80
    MAX_EMPTY_TRAILING_ROWS = 30

    def __init__(self, file_path: str, source_file_id: int, tenant_id: int):
        self.file_path = file_path
        self.source_file_id = source_file_id
        self.tenant_id = tenant_id
        self.workbook = None

    def process(self) -> Dict[str, Any]:
        if not os.path.exists(self.file_path):
            return {"success": False, "error": f"File not found: {self.file_path}"}

        try:
            # IMPORTANT:
            # read_only=False is required because ReadOnlyWorksheet has no merged_cells.
            self.workbook = openpyxl.load_workbook(
                self.file_path,
                data_only=True,
                read_only=False,
            )
        except Exception as exc:
            logger.exception("Failed to open Excel workbook: %s", exc)
            return {"success": False, "error": str(exc)}

        sheets_data: Dict[str, Any] = {}
        successful_sheets = 0
        failed_sheets = 0
        total_rows = 0
        total_data_rows = 0

        try:
            for sheet_index, sheet_name in enumerate(self.workbook.sheetnames):
                try:
                    sheet_data = self._process_sheet(sheet_name, sheet_index)
                    sheets_data[sheet_name] = sheet_data
                    successful_sheets += 1
                    total_rows += sheet_data.get("total_rows", 0)
                    total_data_rows += sheet_data.get("data_row_count", 0)
                except Exception as exc:
                    failed_sheets += 1
                    logger.exception("Sheet '%s' failed: %s", sheet_name, exc)
                    sheets_data[sheet_name] = {
                        "sheet_name": sheet_name,
                        "sheet_index": sheet_index,
                        "error": str(exc),
                        "headers": [],
                        "rows": [],
                        "merged_cells": [],
                        "row_types": {},
                    }
        finally:
            try:
                self.workbook.close()
            except Exception:
                pass

        if successful_sheets == 0:
            return {
                "success": False,
                "error": "All sheets failed during Excel ingestion",
                "failed_sheets": failed_sheets,
                "sheets": sheets_data,
            }

        if total_rows == 0:
            return {
                "success": False,
                "error": "Workbook opened but no rows were extracted",
                "failed_sheets": failed_sheets,
                "sheets": sheets_data,
            }

        return {
            "success": True,
            "file_type": "excel",
            "total_sheets": len(sheets_data),
            "successful_sheets": successful_sheets,
            "failed_sheets": failed_sheets,
            "total_rows": total_rows,
            "total_data_rows": total_data_rows,
            "sheets": sheets_data,
        }

    def _process_sheet(self, sheet_name: str, sheet_index: int) -> Dict[str, Any]:
        ws = self.workbook[sheet_name]

        raw_rows = self._extract_raw_rows(ws)
        merged_cells = self._detect_merged_cells(ws)
        expanded_rows = self._expand_merged_cells(raw_rows, merged_cells)

        row_types = self._classify_rows(expanded_rows)
        header_row_indices, data_start_row = self._detect_headers(expanded_rows, row_types)
        headers = self._build_headers(expanded_rows, header_row_indices)
        normalized_rows = self._normalize_rows(
            expanded_rows=expanded_rows,
            headers=headers,
            row_types=row_types,
            data_start_row=data_start_row,
        )

        data_row_count = sum(1 for r in normalized_rows if r.get("row_type") == "data")

        return {
            "sheet_name": sheet_name,
            "sheet_index": sheet_index,
            "total_rows": len(expanded_rows),
            "total_columns": max((len(r) for r in expanded_rows), default=0),
            "merged_cells": merged_cells,
            "headers": headers,
            "header_row_indices": header_row_indices,
            "data_start_row": data_start_row,
            "row_types": row_types,
            "data_row_count": data_row_count,
            "rows": normalized_rows,
        }

    def _extract_raw_rows(self, ws) -> List[List[Any]]:
        """
        Extract cell values safely.

        Never access cell.row or cell.column.
        EmptyCell objects are avoided by values_only=True.
        """
        rows: List[List[Any]] = []
        trailing_empty = 0

        for row_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            values = list(row)

            # trim trailing empty columns
            while values and _clean_text(values[-1]) == "":
                values.pop()

            if not values or _is_blank_row(values):
                trailing_empty += 1
                # preserve some blanks inside document, stop only after long blank tail
                if trailing_empty > self.MAX_EMPTY_TRAILING_ROWS:
                    break
                rows.append([])
                continue

            trailing_empty = 0
            rows.append(values)

        # trim empty rows at end
        while rows and _is_blank_row(rows[-1]):
            rows.pop()

        return rows

    def _detect_merged_cells(self, ws) -> List[Dict[str, Any]]:
        """
        Detect merged cells.

        Works only in normal worksheet mode, not read_only mode.
        """
        merged = []

        if not hasattr(ws, "merged_cells"):
            return merged

        for rng in ws.merged_cells.ranges:
            min_row, min_col, max_row, max_col = (
                rng.min_row,
                rng.min_col,
                rng.max_row,
                rng.max_col,
            )
            value = ws.cell(row=min_row, column=min_col).value
            merged.append(
                {
                    "range": str(rng),
                    "min_row": min_row,
                    "max_row": max_row,
                    "min_col": min_col,
                    "max_col": max_col,
                    "value": value,
                }
            )

        return merged

    def _expand_merged_cells(
        self,
        raw_rows: List[List[Any]],
        merged_cells: List[Dict[str, Any]],
    ) -> List[List[Any]]:
        if not raw_rows:
            return []

        max_cols = max((len(r) for r in raw_rows), default=0)
        grid = [list(r) + [None] * (max_cols - len(r)) for r in raw_rows]

        for merge in merged_cells:
            value = merge.get("value")
            min_row = merge["min_row"]
            max_row = merge["max_row"]
            min_col = merge["min_col"]
            max_col = merge["max_col"]

            for r in range(min_row, max_row + 1):
                if r < 1 or r > len(grid):
                    continue

                while len(grid[r - 1]) < max_col:
                    grid[r - 1].append(None)

                for c in range(min_col, max_col + 1):
                    grid[r - 1][c - 1] = value

        return grid

    def _classify_rows(self, rows: List[List[Any]]) -> Dict[int, str]:
        """
        Classify rows:
        title, header, subheader, data, footer, blank.
        """
        row_types: Dict[int, str] = {}

        for idx, row in enumerate(rows, start=1):
            non_empty = [_clean_text(v) for v in row if _clean_text(v)]
            non_empty_count = len(non_empty)

            if non_empty_count == 0:
                row_types[idx] = "blank"
                continue

            text_joined = " ".join(non_empty).lower()
            numeric_count = sum(1 for v in row if _to_decimal(v) is not None)
            text_count = non_empty_count - numeric_count

            # footer / note
            if any(k in text_joined for k in ["note:", "notes:", "total", "grand total"]):
                row_types[idx] = "footer"
                continue

            # title rows: few non-empty cells, mostly text, near upper area
            if idx <= 8 and non_empty_count <= 3 and text_count >= 1:
                row_types[idx] = "title"
                continue

            # likely header row
            header_keywords = [
                "sr", "serial", "item", "description", "particular",
                "unit", "rate", "amount", "chapter", "page", "code",
                "labour", "material", "machinery",
            ]
            header_hits = sum(1 for k in header_keywords if k in text_joined)
            if idx <= self.MAX_HEADER_SCAN_ROWS and header_hits >= 2 and numeric_count <= non_empty_count:
                row_types[idx] = "header"
                continue

            # subheader: mostly text, no meaningful numeric rate
            if non_empty_count <= 4 and text_count >= 1 and numeric_count <= 1:
                # Avoid classifying item code rows as subheaders
                if not self._row_has_item_like_code(row):
                    row_types[idx] = "subheader"
                    continue

            # data rows
            if self._looks_like_data_row(row):
                row_types[idx] = "data"
            else:
                row_types[idx] = "subheader"

        return row_types

    def _row_has_item_like_code(self, row: List[Any]) -> bool:
        for value in row[:4]:
            text = _clean_text(value)
            if re.match(r"^\d+(\.\d+)+[a-zA-Z]?$", text):
                return True
            if re.match(r"^[A-Za-z]{0,5}[-/]?\d+(\.\d+)*$", text):
                return True
        return False

    def _looks_like_data_row(self, row: List[Any]) -> bool:
        non_empty = [_clean_text(v) for v in row if _clean_text(v)]
        if len(non_empty) < 2:
            return False

        has_long_text = any(len(t) >= 15 for t in non_empty)
        has_number = any(_to_decimal(v) is not None for v in row)
        has_code = self._row_has_item_like_code(row)

        # SSR rows usually have item code / description / unit / rate.
        return has_long_text and (has_number or has_code)

    def _detect_headers(
        self,
        rows: List[List[Any]],
        row_types: Dict[int, str],
    ) -> Tuple[List[int], int]:
        header_rows = [idx for idx, typ in row_types.items() if typ == "header"]

        if header_rows:
            # collect consecutive header rows around first detected header
            first = header_rows[0]
            collected = []
            for idx in range(max(1, first - 2), min(len(rows), first + 4) + 1):
                if row_types.get(idx) in ("header", "title"):
                    collected.append(idx)
                elif idx > first:
                    break

            collected = sorted(set(collected))
            data_start = max(collected) + 1
            return collected, data_start

        # fallback: first row with multiple text cells
        for idx, row in enumerate(rows[: self.MAX_HEADER_SCAN_ROWS], start=1):
            non_empty = [_clean_text(v) for v in row if _clean_text(v)]
            if len(non_empty) >= 3:
                return [idx], idx + 1

        return [], 1

    def _build_headers(self, rows: List[List[Any]], header_row_indices: List[int]) -> List[Dict[str, Any]]:
        if not rows:
            return []

        max_cols = max((len(r) for r in rows), default=0)
        headers = []

        if not header_row_indices:
            return [
                {
                    "index": col_idx,
                    "key": f"col_{col_idx}",
                    "label": f"Column {col_idx}",
                    "source_labels": [],
                }
                for col_idx in range(1, max_cols + 1)
            ]

        for col_idx in range(1, max_cols + 1):
            labels = []
            for row_idx in header_row_indices:
                if row_idx < 1 or row_idx > len(rows):
                    continue
                row = rows[row_idx - 1]
                if col_idx <= len(row):
                    text = _clean_text(row[col_idx - 1])
                    if text and text not in labels:
                        labels.append(text)

            label = " / ".join(labels) if labels else f"Column {col_idx}"
            headers.append(
                {
                    "index": col_idx,
                    "key": _slug(label, f"col_{col_idx}"),
                    "label": label,
                    "source_labels": labels,
                }
            )

        return headers

    def _normalize_rows(
        self,
        expanded_rows: List[List[Any]],
        headers: List[Dict[str, Any]],
        row_types: Dict[int, str],
        data_start_row: int,
    ) -> List[Dict[str, Any]]:
        normalized = []

        for row_idx, row in enumerate(expanded_rows, start=1):
            row_type = row_types.get(row_idx, "data" if row_idx >= data_start_row else "unknown")

            values = []
            row_data = {}

            for col_idx, header in enumerate(headers, start=1):
                value = row[col_idx - 1] if col_idx <= len(row) else None
                clean_value = _clean_text(value)
                values.append(value)
                row_data[header["key"]] = value

                # also keep display value for UI
                row_data[f"{header['key']}__display"] = clean_value

            normalized.append(
                {
                    "row_index": row_idx,
                    "row_type": row_type,
                    "values": values,
                    "row_data": row_data,
                    "non_empty_count": len([v for v in values if _clean_text(v)]),
                }
            )

        return normalized


class PDFIngestionEngine:
    """
    Production-grade PDF engine with layout-aware extraction and image rendering.
    """

    def __init__(self, file_path: str, source_file_id: int, tenant_id: int):
        self.file_path = file_path
        self.source_file_id = source_file_id
        self.tenant_id = tenant_id
        self.image_paths = {}

    def process(self) -> Dict[str, Any]:
        try:
            import pdfplumber
            import fitz
        except ImportError as exc:
            return {"success": False, "error": f"Required libraries unavailable: {exc}"}

        # 1. Render page images for visual comparison
        try:
            self.image_paths = self._render_page_images()
        except Exception as exc:
            logger.warning("Failed to render PDF page images: %s", exc)

        pages = {}
        try:
            with pdfplumber.open(self.file_path) as pdf:
                for page_index, page in enumerate(pdf.pages, start=1):
                    # Layout-aware text extraction
                    text = page.extract_text(
                        x_tolerance=2,
                        y_tolerance=3,
                        layout=True,
                    ) or ""

                    # High-fidelity table extraction
                    table_settings = {
                        "vertical_strategy": "lines",
                        "horizontal_strategy": "lines",
                        "snap_tolerance": 3,
                        "join_tolerance": 3,
                        "intersection_tolerance": 5,
                        "text_x_tolerance": 2,
                        "text_y_tolerance": 3,
                    }
                    tables = page.extract_tables(table_settings) or []

                    image_path = self.image_paths.get(page_index)
                    
                    pages[page_index] = {
                        "page_number": page_index,
                        "text": text,
                        "tables": tables,
                        "image_path": image_path,
                        "markdown": self._build_page_markdown(page_index, text, tables),
                    }
        except Exception as exc:
            logger.exception("PDF processing failed: %s", exc)
            return {"success": False, "error": str(exc)}

        return {
            "success": True,
            "file_type": "pdf",
            "total_pages": len(pages),
            "pages": pages,
        }

    def _render_page_images(self, zoom=2) -> Dict[int, str]:
        import fitz
        import os
        from django.conf import settings

        output_dir = os.path.join(settings.MEDIA_ROOT, "ssr", "pdf_pages", str(self.source_file_id))
        os.makedirs(output_dir, exist_ok=True)

        doc = fitz.open(self.file_path)
        image_paths = {}

        for page_index in range(len(doc)):
            page = doc[page_index]
            matrix = fitz.Matrix(zoom, zoom)
            pix = page.get_pixmap(matrix=matrix, alpha=False)

            page_num = page_index + 1
            filename = f"page_{page_num:03d}.png"
            full_path = os.path.join(output_dir, filename)
            pix.save(full_path)

            # Store relative path for ImageField
            image_paths[page_num] = os.path.join("ssr", "pdf_pages", str(self.source_file_id), filename)

        doc.close()
        return image_paths

    def _build_page_markdown(self, page_number: int, text: str, tables: List[Any]) -> str:
        parts = []
        parts.append(f"<!-- PAGE: {page_number} -->")
        parts.append(f"# Page {page_number}")
        parts.append("")

        if tables:
            parts.append("## Extracted Tables")
            parts.append("")
            for idx, table in enumerate(tables, start=1):
                parts.append(f"### Table {idx}")
                parts.append("")
                parts.append(self._table_to_markdown(table))
                parts.append("")

        if text:
            parts.append("## Layout Text")
            parts.append("")
            parts.append("```text")
            parts.append(text)
            parts.append("```")

        return "\n".join(parts)

    def _table_to_markdown(self, table: List[List[Any]]) -> str:
        if not table or not any(table):
            return ""

        cleaned = []
        for row in table:
            cleaned.append([
                str(cell).replace("\n", " ").strip() if cell else ""
                for cell in row
            ])

        if not cleaned: return ""
        
        header = cleaned[0]
        body = cleaned[1:]

        md = []
        md.append("| " + " | ".join(header) + " |")
        md.append("| " + " | ".join(["---"] * len(header)) + " |")

        for row in body:
            # Ensure row length matches header
            while len(row) < len(header):
                row.append("")
            md.append("| " + " | ".join(row[:len(header)]) + " |")

        return "\n".join(md)
