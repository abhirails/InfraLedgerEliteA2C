from pathlib import Path
from datetime import datetime

ROOT = Path(".").resolve()
OUT_DIR = ROOT / "code_index"

MAX_FILE_CHARS = 16000

EXCLUDE_DIRS = {
    ".git",
    ".idea",
    ".vscode",
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "dist",
    "build",
    ".next",
    "coverage",
    "staticfiles",
    "media",
    "logs",
    "tmp",
    "temp",
    "code_index",
}

EXCLUDE_FILE_NAMES = {
    "FULLCODEINDEX.md",
    "FULLCODEINDEX.large.backup.md",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "db.sqlite3",
}

ALLOWED_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".json",
    ".md",
    ".yml",
    ".yaml",
    ".txt",
    ".env",
    ".example",
    ".css",
    ".scss",
    ".html",
    ".sql",
}

MODEL_HINTS = {
    "models.py",
    "serializers.py",
    "admin.py",
}

API_HINTS = {
    "views.py",
    "urls.py",
    "routes.py",
    "routers.py",
    "permissions.py",
    "middleware.py",
}

INGESTION_KEYWORDS = {
    "ingestion",
    "upload",
    "extract",
    "parser",
    "pdf",
    "excel",
    "workbook",
    "ocr",
    "markdown",
    "table",
    "celery",
    "task",
}

SCHEMA_KEYWORDS = {
    "schema",
    "dynamic_schema",
    "schema_service",
    "dynamic_schema_service",
    "structure",
    "header",
    "column",
    "datatype",
    "data_type",
    "mapping",
}


def is_hidden_or_excluded(path: Path) -> bool:
    try:
        parts = set(path.relative_to(ROOT).parts)
    except ValueError:
        return True

    if parts & EXCLUDE_DIRS:
        return True

    if path.name in EXCLUDE_FILE_NAMES:
        return True

    return False


def is_allowed_file(path: Path) -> bool:
    if not path.is_file():
        return False

    if is_hidden_or_excluded(path):
        return False

    if path.name in {".env", ".env.example"}:
        return True

    return path.suffix.lower() in ALLOWED_EXTENSIONS


def read_text_safe(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception as exc:
        return f"[Could not read file: {exc}]"

    if len(text) > MAX_FILE_CHARS:
        return (
            text[:MAX_FILE_CHARS]
            + f"\n\n... TRUNCATED. Original file length: {len(text)} characters ..."
        )

    return text


def language_for(path: Path) -> str:
    suffix = path.suffix.lower()

    return {
        ".py": "python",
        ".js": "javascript",
        ".jsx": "jsx",
        ".ts": "typescript",
        ".tsx": "tsx",
        ".json": "json",
        ".md": "markdown",
        ".yml": "yaml",
        ".yaml": "yaml",
        ".txt": "text",
        ".env": "bash",
        ".example": "text",
        ".css": "css",
        ".scss": "scss",
        ".html": "html",
        ".sql": "sql",
    }.get(suffix, "text")


def relative(path: Path) -> str:
    return str(path.relative_to(ROOT)).replace("\\", "/")


def file_contains_any(path: Path, keywords: set[str]) -> bool:
    rel = relative(path).lower()
    name = path.name.lower()

    if any(keyword in rel or keyword in name for keyword in keywords):
        return True

    try:
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
    except Exception:
        return False

    return any(keyword in text for keyword in keywords)


def collect_files() -> list[Path]:
    return sorted(
        [path for path in ROOT.rglob("*") if is_allowed_file(path)],
        key=lambda p: relative(p).lower(),
    )


def write_index(output_file: Path, title: str, files: list[Path]) -> None:
    lines = []

    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Project root: `{ROOT}`")
    lines.append(f"Files indexed: `{len(files)}`")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## File List")
    lines.append("")

    for file in files:
        lines.append(f"- `{relative(file)}`")

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Source Code")
    lines.append("")

    for file in files:
        lang = language_for(file)
        content = read_text_safe(file)

        lines.append(f"### File: `{relative(file)}`")
        lines.append("")
        lines.append(f"```{lang}")
        lines.append(content)
        lines.append("```")
        lines.append("")

    output_file.write_text("\n".join(lines), encoding="utf-8")

    size_mb = output_file.stat().st_size / 1024 / 1024
    print(f"✅ Created {relative(output_file)} - {size_mb:.2f} MB")


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)

    files = collect_files()

    backend_files = [
        file for file in files
        if relative(file).startswith("backend/")
    ]

    frontend_files = [
        file for file in files
        if relative(file).startswith("frontend/")
    ]

    models_files = [
        file for file in backend_files
        if file.name in MODEL_HINTS
        or "/models/" in relative(file)
        or relative(file).endswith("/models.py")
    ]

    api_files = [
        file for file in backend_files
        if file.name in API_HINTS
        or "/api/" in relative(file).lower()
        or "/views/" in relative(file).lower()
        or "/routes/" in relative(file).lower()
        or "/serializers/" in relative(file).lower()
    ]

    ingestion_files = [
        file for file in backend_files
        if file_contains_any(file, INGESTION_KEYWORDS)
    ]

    schema_service_files = [
        file for file in files
        if file_contains_any(file, SCHEMA_KEYWORDS)
    ]

    write_index(
        OUT_DIR / "backend_index.md",
        "Backend Code Index",
        backend_files,
    )

    write_index(
        OUT_DIR / "frontend_index.md",
        "Frontend Code Index",
        frontend_files,
    )

    write_index(
        OUT_DIR / "models_index.md",
        "Models Code Index",
        models_files,
    )

    write_index(
        OUT_DIR / "api_index.md",
        "API Code Index",
        api_files,
    )

    write_index(
        OUT_DIR / "ingestion_index.md",
        "Ingestion Code Index",
        ingestion_files,
    )

    write_index(
        OUT_DIR / "schema_service_index.md",
        "Schema Service Code Index",
        schema_service_files,
    )

    summary = f"""# Code Index Summary

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Index Files

| File | Purpose |
|---|---|
| `backend_index.md` | Complete backend source index |
| `frontend_index.md` | Complete frontend source index |
| `models_index.md` | Django models, serializers, admin-related files |
| `api_index.md` | API views, URLs, routes, middleware, permissions |
| `ingestion_index.md` | Upload, Excel/PDF parsing, OCR, Celery, ingestion pipeline |
| `schema_service_index.md` | Dynamic schema, table structure, headers, columns, mapping logic |

## Recommended Usage

Use focused files instead of opening one massive `FULLCODEINDEX.md`.

Examples:

```text
Read code_index/ingestion_index.md and fix ingestion bugs.
Read code_index/schema_service_index.md and improve dynamic schema detection.
Read code_index/api_index.md and check API endpoint mismatch.
Read code_index/frontend_index.md and fix SSR Explorer rendering issue.
```
"""
    (OUT_DIR / "summary.md").write_text(summary, encoding="utf-8")
    print(f"✅ Created {relative(OUT_DIR / 'summary.md')}")

if __name__ == "__main__":
    main()
