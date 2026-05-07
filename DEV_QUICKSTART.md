# 🌐 InfraLedger Elite A2C – Quick‑Start Guide (Local Development)

> This guide walks you through getting the **entire platform** running on a single machine with Docker.  
> It covers environment setup, Docker compose, DB migrations, seed data, and how to reach the API / health‑check endpoints.

---

## 1️⃣ Prerequisites

| Tool | Minimum version | Why |
|------|----------------|-----|
| **Docker Engine** | 20.10+ | Runs PostgreSQL, Redis, Django, Celery, Nginx |
| **Docker‑Compose** | 2.0+ (the `docker compose` CLI) | Orchestrates the containers |
| **Git** | any | Checkout the source |
| **Python 3.11+** *(optional)* | – | Needed only if you want to run management commands outside Docker (e.g. for debugging). |
| **Google Gemini API key** *(optional)* | – | Required for AI calls (`GEMINI_API_KEY`). The platform works without it (AI calls will fail gracefully). |

> **Tip:** On macOS/Windows you can install Docker Desktop (includes compose). On Linux install the `docker.io` and `docker-compose-plugin` packages.

---

## 2️⃣ Clone the Repository

```bash
git clone https://github.com/your‑org/infraledger.git   # <-- adjust URL if needed
cd infraledger/backend
```

All project files live under `backend/`.

---

## 3️⃣ Create a Local `.env` File

A ready‑made template exists at the repository root:

```bash
cp .env.example .env
```

Edit the new `.env` with your favourite editor (`nano .env`).  
Only a handful of variables need to be changed for local dev:

| Variable | Recommended value (dev) | Description |
|----------|------------------------|-------------|
| `DEBUG` | `True` | Enables verbose logging and the Django admin. |
| `SECRET_KEY` | any long random string (e.g. generate with `openssl rand -hex 32`) | Django’s secret. |
| `DATABASE_URL` | *Leave empty* – Docker compose will build the URL from the other DB vars. |
| `POSTGRES_USER` | `infraredger` (default) |
| `POSTGRES_PASSWORD` | `password` (default) |
| `POSTGRES_DB` | `infraredger` |
| `GEMINI_API_KEY` | *(optional)* your Gemini key – **do not commit**. |
| `FERNET_KEY` | *(optional)* for encrypted fields – you can leave blank. |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` |
| `CORS_ALLOWED_ORIGINS` | `http://localhost:5173,http://localhost:3005` (or whatever front‑end URLs you use) |

> **Important:** Do **not** commit `.env` – it contains secrets.

---

## 4️⃣ Spin‑up the Docker Stack

The `docker-compose.yml` at the repo root defines:

- **PostgreSQL** (`db`) – persistent volume `pgdata`.
- **Redis** (`redis`) – persistent volume `redisdata`.
- **Django API** (`api`).
- **Celery workers** – one default (`celery-default`) and one ingestion‑heavy (`celery-ingestion`).
- **Celery beat** (`celery-beat`).
- **Celery Flower** (monitoring) – exposed on port **5555**.
- **Nginx** reverse‑proxy (optional; you can talk directly to the API on `localhost:8000`).

Run everything in the background:

```bash
docker compose up -d
```

Docker will:

1. Pull the official PostgreSQL & Redis images.
2. Build the Django image from `Dockerfile` (included in the repo).
3. Create 2 GiB+ of persistent storage for media and DuckDB (`mediadata`, `duckdbdata`).

#### 4.1 Verify containers are healthy

```bash
docker compose ps
# You should see all services with STATUS "Up"
```

**If any container aborts:** inspect its logs for the cause.

```bash
docker compose logs <service-name>      # e.g. docker compose logs db
```

---

## 5️⃣ Wait for the Database to Become Ready

The `api` container runs a **startup shim** (`wait_for_db.py`) that spins until PostgreSQL accepts connections.  
You can also manually check:

```bash
docker compose exec db pg_isready -U infraredger
```

When it returns `accepting connections`, proceed.

---

## 6️⃣ Run Django Migrations

All model changes (≈ 960 migrations) live inside the various app folders.  
From the host (or via the `api` container) run:

```bash
# Using the container (recommended)
docker compose exec api python manage.py migrate
```

This will:

- Create all tables (`core_client`, `ssr_version`, `project_estimate`, …).
- Apply constraints, indexes, and default data (e.g., the `UniqueConstraint` on file checksum).

> **First‑time tip:** If you ever need to drop everything and start fresh, you can delete the volume `pgdata` (`docker volume rm infraledger_pgdata`) **and** the `mediadata` volume if you want a clean slate.

---

## 7️⃣ Load Development Seed Data

Two helper scripts live in the repository:

| Script | What it does | How to run |
|--------|--------------|------------|
| `seed_full.py` | Creates a **default tenant**, an admin user, an SSR version with a handful of items, a project estimate, BOQ items, a contractor, a tender, a bid and bid‑items. This is enough to test the entire workflow (SSR → Estimate → Tender → Bid). | `docker compose exec api python seed_full.py` |
| `seed_phase2.py` | Adds a second SSR version and a second estimate – useful when you want multiple versions/tenants. | `docker compose exec api python seed_phase2.py` |

Both scripts use the **core** model `Client` (the tenant) – you **do not** need the old `apps.tenant` shim.

**After running the seeds**, you’ll have:

- Tenant: `schema_name="public"` (named *Default Organization*).  
- Admin user: `username=admin`, password=`admin123`.  
- A handful of SSR items (`SSRItem`) and a locked estimate (if you trigger the lock flow).  

You can now authenticate the API with the admin credentials.

---

## 8️⃣ (Optional) Create a Super‑User via Django Manage‑Command

If you want to set a custom password or other users:

```bash
docker compose exec api python manage.py createsuperuser
# Follow the prompts (username, email, password).
```

The user will automatically be linked to the default tenant because of the `User.tenant` FK.

---

## 9️⃣ Verify the System Is Up

### 9.1 Health‑Check Endpoint

```bash
curl http://localhost:8000/api/v1/core/health/
# Expected JSON response showing DB, Redis, storage health statuses.
```

If you prefer the UI, open a browser at `http://localhost:8000/api/v1/core/health/`.

### 9.2 Admin UI

```text
http://localhost:8000/admin/
```

Login with the admin credentials (`admin` / `admin123`).  
You’ll see all apps (SSR, Estimator, Tender, Vision, etc.) under the *InfraLedger* admin.

### 9.3 Celery Flower (monitor workers)

```text
http://localhost:5555/
```

Default basic‑auth credentials are pulled from the environment (`FLOWER_BASIC_AUTH`). The example `.env` sets them to `admin:admin`.  

You can watch the ingestion queue, default queue, task history, and any failures.

---

## 10️⃣ Using the API

All endpoints are protected by JWT (DRF SimpleJWT) **or** Django session auth (if you’re logged in via the admin).  
Typical flow for a developer:

1. **Obtain a token**

   ```bash
   curl -X POST http://localhost:8000/api/v1/auth/token/ \
        -H "Content-Type: application/json" \
        -d '{"username":"admin","password":"admin123"}'
   ```

   Response contains `access` and `refresh` tokens.

2. **Attach token to requests**

   ```bash
   export TOKEN=$(jq -r .access <<'EOF'
   # paste the JSON response here
   EOF
   )
   curl -H "Authorization: Bearer $TOKEN" http://localhost:8000/api/v1/ssr/explorer/source_files/
   ```

3. **Sample endpoints**

   - `GET /api/v1/ssr/explorer/source_files/` – list all uploaded SSR source files.  
   - `POST /api/v1/documents/documents/pdf/` – upload a PDF for document extraction.  
   - `POST /api/v1/vision/upload/<project_id>/` – upload a site‑capture image (triggers AI analysis).  

All endpoints follow the pattern `/api/v1/<app>/...` and respect **tenant isolation**: the middleware extracts the tenant from the sub‑domain (`tenant.example.com`) **or** from the authenticated user’s `tenant` field. In local dev you’ll usually rely on the user‑tenant.

---

## 11️⃣ Running the Workers Manually (Optional)

If you prefer to start Celery workers outside Docker (e.g., for debugging), you can attach a shell to the container:

```bash
docker compose exec celery-ingestion bash
celery -A config worker -Q ingestion -l info
```

Similarly for the default queue:

```bash
docker compose exec celery-default bash
celery -A config worker -Q default -l info
```

The `-A config` flag points to the `config` package where the Celery app is defined (`config.celery.app`).

---

## 12️⃣ Common Gotchas & Debug Tips

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| `django.core.exceptions.ImproperlyConfigured: SECRET_KEY` | `.env` missing or `SECRET_KEY` empty in production mode (`DEBUG=False`). | Set a non‑empty `SECRET_KEY` in `.env`. |
| API returns 500 “Tenant could not be resolved” | `TenantMiddleware` didn’t find a tenant (no sub‑domain & user not authenticated). | Use `admin` credentials or add a `Domain` entry (e.g., `localhost` → your tenant) – the seed scripts already create this. |
| Celery task never runs / queue stays empty | Worker not attached to the correct queue. | In `docker-compose.yml` the ingestion worker uses `--queues=ingestion`. Ensure you call the ingestion endpoints (e.g., PDF upload) which route tasks to that queue. |
| `psycopg2` connection errors | PostgreSQL container not ready or wrong port. | Wait for `docker compose logs db` to show `accepting connections`. Or run `docker compose exec db pg_isready`. |
| `File not found` during PDF or Excel ingestion | The file path inside the container is wrong. | Ensure the uploaded file is stored under `/app/media` (mounted volume). The `api` container has write access there. |
| `PermissionDenied` on SSR promotion | Staging items have `review_status` != `reviewed`. | Use the `/api/v1/ssr/items/staging/bulk_review/` endpoint or set `review_status="reviewed"` manually (as done in the test suite). |
| Migrations “column … already exists” after rerunning seeds | You didn’t drop the DB volume before re‑initialising. | `docker compose down -v` (removes all volumes) then `docker compose up -d`. |

---

## 13️⃣ TL;DR – One‑liner for a clean start

```bash
# 1. Clone
git clone https://github.com/your-org/infraledger.git && cd infraledger/backend

# 2. Env
cp .env.example .env && nano .env   # adjust DEBUG=True, SECRET_KEY, etc.

# 3. Start containers
docker compose up -d

# 4. Wait for DB (optional: `docker compose exec db pg_isready -U infraredger`)

# 5. Migrate
docker compose exec api python manage.py migrate

# 6. Load demo data
docker compose exec api python seed_full.py
docker compose exec api python seed_phase2.py   # optional second phase

# 7. Verify
curl http://localhost:8000/api/v1/core/health/
# Browse http://localhost:8000/admin/ (admin / admin123)
# Open Flower at http://localhost:5555/
```
