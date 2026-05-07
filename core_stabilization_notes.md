# Core Stabilization Notes

This script targets the four issues you highlighted:

1. Duplicate utility drift:
   - `apps/core/utils.py` becomes the canonical utility location.
   - `apps/ssr/utils.py` becomes a compatibility shim.

2. AIResilienceEngine silent failure:
   - The script attempts a conservative replacement of `return None` after the
     "All AI models failed" log with a `RuntimeError`.
   - It does not replace the full class.

3. SSRItem truncation:
   - Search results show `SSRItem.save()` already has `except SSRItem.DoesNotExist`.
   - The real visible truncation is `SSRItem.delete()` stopping after:
     `if self.version.status in ("active", "archived", "superseded")`
   - The script replaces that delete method safely.

4. Celery ghost task window:
   - `SSRSourceFileViewSet.process()` is patched to call `process_ssr_upload.apply_async`
     inside `transaction.on_commit()`, so a Celery task is queued only after the
     DB transaction commits.

## Run

```bash
cd ~/ZAI/Z3.1
python apply_core_stabilization.py
```

## Verify

```bash
cd backend
python manage.py check
python manage.py test apps.ssr apps.core apps.ai_agent
```

## Important

The script creates `.bak` backups beside modified files.
