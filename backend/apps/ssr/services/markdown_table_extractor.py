import re
from typing import List, Dict, Any


def clean_cell(value: str) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def is_separator_row(line: str) -> bool:
    """
    Detect markdown separator rows:
    |---|---|
    | :--- | ---: |
    """
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if not cells:
        return False

    return all(
        re.fullmatch(r":?-{3,}:?", cell or "")
        for cell in cells
    )


def is_markdown_table_line(line: str) -> bool:
    return line.strip().startswith("|") and line.strip().endswith("|")


def parse_markdown_table(lines: List[str]) -> Dict[str, Any]:
    """
    Parse one markdown table block into headers + row dictionaries.
    """
    if len(lines) < 2:
        return {
            "headers": [],
            "rows": [],
            "raw_markdown": "\n".join(lines),
            "confidence": 0.0,
        }

    header_line = lines[0]
    separator_line = lines[1]

    if not is_separator_row(separator_line):
        return {
            "headers": [],
            "rows": [],
            "raw_markdown": "\n".join(lines),
            "confidence": 0.0,
        }

    headers = [
        clean_cell(cell)
        for cell in header_line.strip().strip("|").split("|")
    ]

    rows = []

    for line in lines[2:]:
        if not is_markdown_table_line(line):
            continue

        cells = [
            clean_cell(cell)
            for cell in line.strip().strip("|").split("|")
        ]

        while len(cells) < len(headers):
            cells.append("")

        row = {
            headers[i] or f"Column {i + 1}": cells[i]
            for i in range(len(headers))
        }

        rows.append(row)

    confidence = 1.0 if headers and rows else 0.5 if headers else 0.0

    return {
        "headers": headers,
        "rows": rows,
        "raw_markdown": "\n".join(lines),
        "row_count": len(rows),
        "column_count": len(headers),
        "confidence": confidence,
    }


def extract_markdown_tables(markdown: str) -> List[Dict[str, Any]]:
    """
    Extract all GitHub-style markdown tables from a markdown document.
    """
    tables = []
    current_block = []

    lines = markdown.splitlines()

    for line in lines:
        if is_markdown_table_line(line):
            current_block.append(line)
        else:
            if current_block:
                parsed = parse_markdown_table(current_block)
                if parsed["headers"] or parsed["rows"]:
                    tables.append(parsed)
                current_block = []

    if current_block:
        parsed = parse_markdown_table(current_block)
        if parsed["headers"] or parsed["rows"]:
            tables.append(parsed)

    return tables


def looks_like_pipe_row(line: str) -> bool:
    return line.count("|") >= 3


def extract_loose_pipe_tables(markdown: str) -> List[Dict[str, Any]]:
    """
    Extract table-like blocks where rows contain pipes but do not have markdown separators.
    Useful for SSR PDF reconstructed text.
    """
    tables = []
    block = []

    for line in markdown.splitlines():
        clean = line.strip()

        if looks_like_pipe_row(clean):
            block.append(clean)
        else:
            if len(block) >= 2:
                tables.append(parse_loose_pipe_block(block))
            block = []

    if len(block) >= 2:
        tables.append(parse_loose_pipe_block(block))

    return tables


def parse_loose_pipe_block(lines: List[str]) -> Dict[str, Any]:
    rows_raw = []

    for line in lines:
        cells = [
            clean_cell(cell)
            for cell in line.strip().strip("|").split("|")
        ]
        cells = [c for c in cells if c != ""]
        if cells:
            rows_raw.append(cells)

    max_cols = max((len(r) for r in rows_raw), default=0)

    headers = infer_headers(rows_raw, max_cols)

    rows = []
    for raw in rows_raw:
        while len(raw) < len(headers):
            raw.append("")

        row = {
            headers[i]: raw[i]
            for i in range(len(headers))
        }
        rows.append(row)

    return {
        "headers": headers,
        "rows": rows,
        "raw_markdown": "\n".join(lines),
        "row_count": len(rows),
        "column_count": len(headers),
        "confidence": 0.65,
    }


def infer_headers(rows_raw: List[List[str]], max_cols: int) -> List[str]:
    """
    Infer SSR-like table headers.
    """
    if max_cols >= 6:
        return [
            "sr_no",
            "classification",
            "item_no",
            "description",
            "unit",
            "rate",
        ][:max_cols]

    return [f"column_{i + 1}" for i in range(max_cols)]


def extract_all_tables_from_markdown(markdown: str) -> List[Dict[str, Any]]:
    tables = []

    # Standard markdown tables
    tables.extend(extract_markdown_tables(markdown))
    
    # Loose pipe tables (only if no standard tables were found in those areas)
    # Actually, the user's logic extends both. Let's stick to their proposal.
    tables.extend(extract_loose_pipe_tables(markdown))

    # remove empty tables
    tables = [
        table for table in tables
        if table.get("rows")
    ]

    return tables
