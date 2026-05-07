# SSR Ingestion & Promotion Pipeline

This document maps the flow of data from a raw PDF/Excel upload to a canonical SSR item in a governed version.

```mermaid
sequenceDiagram
    participant U as User
    participant API as SSR API (Django)
    participant C as Celery Worker
    participant DB as Database (Postgres)
    participant AI as AI Resilience Engine

    U->>API: POST /ssr/source-files/ (Upload)
    API->>DB: Save SSRSourceFile
    API->>U: 201 Created

    U->>API: POST /ssr/source-files/{id}/process/
    API->>DB: Create SSRIngestionTask (status: pending)
    API->>C: Queue 'process_ssr_upload'
    API-->>U: 202 Accepted (task_id)

    rect rgb(240, 240, 240)
        Note over C,AI: Async Processing
        C->>DB: Update Task (status: processing)
        C->>C: Extract Tables (Excel/PDF)
        C->>DB: Save SSRMarkdownPage / SSRSheet
        C->>DB: Save SSRExtractedTable
    end

    U->>API: POST /ssr/datasets/build/
    API->>C: Queue 'build_file_dataset_task'
    
    rect rgb(230, 240, 255)
        Note over C,AI: Analysis & Normalization
        C->>AI: Analyze Table Structure (Fingerprint)
        AI-->>C: Predicted Type + Confidence
        C->>DB: Save SSRTableFingerprint
        C->>C: Group & Normalize Rows
        C->>DB: Save SSRNormalizedTableRow
        C->>DB: Save SSRItemStaging (pending review)
        C->>DB: Update Dataset (status: ready)
    end

    U->>API: GET /ssr/staging-items/review_queue/
    API-->>U: List of items needing review

    U->>API: POST /ssr/staging-items/bulk_promote/
    API->>DB: Start transaction
    API->>DB: Validate item_code uniqueness
    API->>DB: Create SSRItem (Canonical)
    API->>DB: Update SSRVersion (Total Items)
    API->>DB: Update Staging (status: promoted)
    API->>DB: Commit transaction
    API-->>U: 200 OK (promoted_count)
```

## Key Components

### 1. Ingestion Task
The primary entry point for raw file processing. It handles the "heavy lifting" of reading files and creating the initial structural snapshots (Markdown/Sheets).

### 2. Fingerprinting Engine
Uses `SSRTableFingerprint` to classify tables before they are grouped. This prevents "group pollution" where multiple unrelated tables are incorrectly merged into a single schema.

### 3. Promotion Service
The final gatekeeper. It ensures that only reviewed, high-quality data enters the canonical `SSRItem` table. It enforces version-level immutability and tenant-scoping.
