#!/usr/bin/env python3
"""
Apply runtime hardening fixes that are difficult to express as a safe unified diff.

Run from project root:
    python apply_runtime_hardening.py
"""

from pathlib import Path

ROOT = Path.cwd()


def backup(path: Path) -> None:
    if path.exists():
        bak = path.with_suffix(path.suffix + ".bak")
        bak.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"Backup created: {bak}")


def add_validate_rates() -> None:
    path = ROOT / "backend/apps/ssr/models.py"
    if not path.exists():
        print("SKIP: ssr/models.py not found")
        return

    text = path.read_text(encoding="utf-8")
    if "def validate_rates(self):" in text:
        print("OK: SSRItem.validate_rates already exists")
        return

    marker = "class SSRItem("
    idx = text.find(marker)
    if idx == -1:
        print("SKIP: SSRItem class not found")
        return

    insert_idx = text.find("    def delete(self", idx)
    if insert_idx == -1:
        next_class = text.find("\\nclass ", idx + len(marker))
        insert_idx = next_class if next_class != -1 else len(text)

    method = """
    def validate_rates(self):
        \"\"\"Validate rate consistency and set validation flags.\"\"\"
        from decimal import Decimal

        errors = []

        if self.rate is not None and self.rate < 0:
            errors.append("Rate cannot be negative")

        if self.rate and (self.labour_rate or self.material_rate or self.machinery_rate):
            breakdown_sum = (
                (self.labour_rate or Decimal("0"))
                + (self.material_rate or Decimal("0"))
                + (self.machinery_rate or Decimal("0"))
            )
            if breakdown_sum > 0 and abs(self.rate - breakdown_sum) > Decimal("0.50"):
                errors.append(
                    f"Rate breakdown ({breakdown_sum}) does not match total rate ({self.rate})"
                )

        if not self.item_code or not str(self.item_code).strip():
            errors.append("Item code is required")
        if not self.description or not str(self.description).strip():
            errors.append("Description is required")
        if not self.unit or not str(self.unit).strip():
            errors.append("Unit is required")

        self.validation_errors = errors
        self.is_validated = len(errors) == 0
        return self.is_validated

"""

    backup(path)
    path.write_text(text[:insert_idx] + method + text[insert_idx:], encoding="utf-8")
    print("Added SSRItem.validate_rates()")


def add_ai_resilience_singleton_only() -> None:
    path = ROOT / "backend/apps/core/ai_resilience.py"
    if not path.exists():
        print("SKIP: ai_resilience.py not found")
        return

    text = path.read_text(encoding="utf-8")
    if "def get_resilience_engine(" in text:
        print("OK: get_resilience_engine already exists")
        return

    addition = """

_engine_singleton = None
_engine_lock = threading.Lock()


def get_resilience_engine() -> "AIResilienceEngine":
    \"""Thread-safe singleton accessor for AIResilienceEngine.\"""
    global _engine_singleton

    if _engine_singleton is None:
        with _engine_lock:
            if _engine_singleton is None:
                _engine_singleton = AIResilienceEngine()

    return _engine_singleton
"""

    backup(path)
    path.write_text(text.rstrip() + addition + "\n", encoding="utf-8")
    print("Added get_resilience_engine() singleton")


def main():
    add_validate_rates()
    add_ai_resilience_singleton_only()
    print("\nNext:")
    print("  cd backend")
    print("  python manage.py check")
    print("  python manage.py test apps.ssr apps.documents apps.core")


if __name__ == "__main__":
    main()
