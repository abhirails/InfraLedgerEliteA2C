# Claude Code – InfraLedger Elite A2C

Engineering guidelines and build commands for the InfraLedger Elite platform.

## 🛠 Build & Environment

### Project Layout
- `backend/`: Django core (PostgreSQL, Redis, DuckDB, Celery)
- `frontend/`: React application (Vite-based)
- `docs/`: System architecture and API documentation

### Environment Setup
1. `cp .env.example .env` at the root.
2. `docker compose up -d` to start the infrastructure.
3. `docker compose exec api python manage.py migrate` to apply schema changes.
4. `docker compose exec api python seed_full.py` to load test data.

### Common Commands
- **Install Dependencies**: `pip install -r backend/requirements.txt` (local) or `npm install` (frontend).
- **Run Development Server**: `docker compose up` or `python backend/manage.py runserver`.
- **Run Frontend**: `cd frontend && npm run dev`.
- **Run Migrations**: `python backend/manage.py makemigrations` followed by `migrate`.
- **Run Workers**: `celery -A config worker -l info -Q ingestion,default`.

## 🧪 Testing

### Backend Tests (pytest)
- **Run all tests**: `docker compose exec api pytest`
- **Run specific app**: `docker compose exec api pytest apps/ssr/tests/`
- **Run with coverage**: `docker compose exec api pytest --cov=apps`

### Frontend Tests
- **Run vitest**: `npm test` (inside frontend directory)

## 📏 Coding Standards

### Utility Centralization
- **Generic Utilities**: Use `apps/core/utils.py` for non-domain logic (JSON sanitization, hashing).
- **Engineering Utilities**: Use `apps/ssr/services/unified_schema_service.py` for SSR-specific logic (units, rates, signatures).
- **Avoid Duplication**: Do not create local utility copies; import from canonical locations.

### Database & Models
- **Tenant Isolation**: Always inherit from `TenantScopedViewSetMixin` for APIs.
- **Immutability**: Governed SSR versions (`active`, `archived`) are immutable. Always check `self.status` in `save()` and `delete()` overrides.
- **Audit Logging**: Use `apps.core.models.AuditLog` for business-critical state changes.

### AI & Resilience
- **AI Engine**: Use `get_resilience_engine()` from `apps.core.ai_resilience` for model calls.
- **Resilience**: Ensure `None` is handled gracefully if all AI fallback models fail.
- **Cost Tracking**: All AI calls must include `tenant_id` for budget enforcement.

### Async Workflows
- **Ghost Tasks**: Dispatch Celery tasks **outside** of atomic blocks (e.g., using `transaction.on_commit` or after the `with transaction.atomic()` block) to ensure tasks only trigger after database commits.
- **Queues**: Large ingestion tasks belong in the `ingestion` queue; lightweight tasks stay in `default`.
