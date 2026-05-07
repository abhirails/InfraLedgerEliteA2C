# Runtime Bug Fix Suite Notes

Based on the uploaded Comprehensive Fix & Enhancement Suite.

## Included in the patch

1. `documents/tasks.py`
   - Replaces missing/wrong `DynamicConsolidationService` usage with `UnifiedConsolidationService`.
   - Marks document failed safely.
   - Uses `Ignore` for Celery failure handling.

2. `ssr/tasks/pdf_ingestion.py`
   - Uses `file_path` first, with fallback to `original_file`.
   - Adds transaction locking.
   - Fixes status updates.
   - Preserves failure state.

3. `ssr/api/urls.py`
   - Adds missing explicit routes:
     - `staging-items/bulk-review/`
     - `staging-items/ai-reconstruct/`

## Included in the helper script

1. Adds `SSRItem.validate_rates()` safely if missing.
2. Adds `get_resilience_engine()` singleton if missing.

## Deliberately not included

1. Full replacement of `AIResilienceEngine`
   - Too risky without the exact full file.
   - The safer immediate fix is the singleton accessor only.

2. Large purge replacement
   - Earlier patches already handled purge/schema_name/duplicate-task issues.
   - Replacing the whole purge method again may conflict.

3. Performance/cache/refactor/test files
   - Useful, but not runtime blockers.
   - Apply after `manage.py check` is clean.

## Apply

```bash
cd ~/ZAI/Z3.1
git apply infraledger_runtime_bugfix_suite.patch
python apply_runtime_hardening.py
```

## Verify

```bash
cd backend
python manage.py check
python manage.py test apps.ssr apps.documents apps.core
```
