# Missing Import Compatibility Patch

This patch adds small compatibility modules for imports that the latest overview flagged as likely missing.

## Files added

- `backend/apps/core/retry.py`
- `backend/apps/core/financial.py`
- `backend/apps/core/exceptions.py`
- `backend/apps/core/validators.py`
- `backend/apps/ssr/utils.py`
- `backend/apps/tenant/models.py`

## Why this is safe

These files are compatibility shims/helpers. They do not change database schema and do not modify existing business flows.

## Important

If any of these files already exist in your real repo, do not blindly overwrite them. Compare first:

```bash
ls backend/apps/core/retry.py
ls backend/apps/core/financial.py
ls backend/apps/core/exceptions.py
ls backend/apps/core/validators.py
ls backend/apps/ssr/utils.py
ls backend/apps/tenant/models.py
```

If they do not exist, apply:

```bash
cd ~/ZAI/Z3.1
git apply infraledger_missing_import_shims.patch
```

Then run:

```bash
cd backend
python manage.py check
python manage.py test
```

## Next likely fix after this

Inspect `documents/tasks.py` and repair the `DynamicConsolidationService` import/NameError, because that depends on exact class names inside `documents/services/dynamic_consolidation_service.py`.
