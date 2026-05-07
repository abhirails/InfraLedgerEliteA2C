# SSR API Reference

This document covers the core endpoints for the Schedule of Rates (SSR) management system.

## 1. Source Files

### `POST /api/ssr/source-files/`
Upload a new SSR source file (Excel or PDF).

**Payload:**
- `file_name`: String
- `file_type`: "excel" | "pdf"
- `file_path`: File (Multipart)

### `POST /api/ssr/source-files/{id}/process/`
Trigger the ingestion pipeline for a file.

**Response:**
```json
{
  "task_id": 123,
  "celery_task_id": "uuid-..."
}
```

---

## 2. Staging & Review

### `GET /api/ssr/staging-items/review_queue/`
Get a list of items extracted from files that require human review.

**Query Params:**
- `min_confidence`: Float (default 0.7)
- `task_id`: Integer (optional)

### `POST /api/ssr/staging-items/bulk_review/`
Mark items as reviewed or rejected.

**Payload:**
```json
{
  "staging_ids": [1, 2, 3],
  "action": "review"
}
```

### `POST /api/ssr/staging-items/bulk_promote/`
Promote reviewed items into a canonical SSR version.

**Payload:**
```json
{
  "staging_ids": [1, 2, 3],
  "version_id": 42
}
```

---

## 3. Governance (Versions)

### `GET /api/ssr/versions/`
List all SSR versions for the tenant.

### `POST /api/ssr/versions/{id}/activate/`
Activate a draft version. This archives the previous active version and creates an immutable snapshot of all items.

---

## 4. Administration

### `POST /api/ssr/source-files/purge/`
**DANGER:** Deletes ALL SSR data for the current tenant. Requires ADMIN role.

**Payload:**
```json
{
  "confirm_phrase": "PURGE-{SUBDOMAIN}"
}
```
