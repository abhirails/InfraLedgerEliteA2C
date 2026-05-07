from pathlib import Path

ROOT = Path(".")
OUTPUT = ROOT / "FULLCODEINDEX.md"

EXCLUDE_DIRS = {
    ".git",
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    "dist",
    "build",
    ".next",
    "coverage",
    "staticfiles",
    "media",
    "logs",
    "code_index",
}

EXCLUDE_FILES = {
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
    ".html",
}

MAX_FILE_CHARS = 12000


def should_skip(path: Path) -> bool:
    parts = set(path.parts)

    if parts & EXCLUDE_DIRS:
        return True

    if path.name in EXCLUDE_FILES:
        return True

    if path.suffix not in ALLOWED_EXTENSIONS and path.name not in {".env", ".env.example"}:
        return True

    return False


def language_for(path: Path) -> str:
    mapping = {
        ".py": "python",
        ".js": "javascript",
        ".jsx": "jsx",
        ".ts": "typescript",
        ".tsx": "tsx",
        ".json": "json",
        ".md": "markdown",
        ".yml": "yaml",
        ".yaml": "yaml",
        ".css": "css",
        ".html": "html",
        ".txt": "text",
    }
    return mapping.get(path.suffix, "text")


def safe_read(path: Path) -> str:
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


def build_tree() -> str:
    lines = ["## Project Structure", ""]

    for path in sorted(ROOT.rglob("*")):
        if path == OUTPUT:
            continue

        if should_skip(path):
            continue

        depth = len(path.relative_to(ROOT).parts) - 1
        indent = "  " * depth
        marker = "📁" if path.is_dir() else "📄"
        lines.append(f"{indent}- {marker} {path.name}")

    return "\n".join(lines)


def build_source_index() -> str:
    lines = ["", "## Source Code", ""]

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue

        if should_skip(path):
            continue

        rel = path.relative_to(ROOT)
        lang = language_for(path)
        content = safe_read(path)

        lines.append(f"### File: `{rel}`")
        lines.append("")
        lines.append(f"```{lang}")
        lines.append(content)
        lines.append("```")
        lines.append("")

    return "\n".join(lines)


def main():
    content = [
        "# InfraLedger Elite A2C - Safe Code Index",
        "",
        "> Generated safely with file exclusions and truncation.",
        "",
        build_tree(),
        build_source_index(),
    ]

    OUTPUT.write_text("\n".join(content), encoding="utf-8")
    print(f"Generated {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    main()
