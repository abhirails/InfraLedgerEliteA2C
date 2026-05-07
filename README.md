# InfraLedger Elite - Government Engineering ERP

InfraLedger Elite is a production-grade, multi-tenant Engineering ERP
designed for government infrastructure projects. It automates the entire
lifecycle from Schedule of Rates (SSR) ingestion to Project Closure and
DLP management, powered by Google Gemini AI and DuckDB analytics.

## 🚀 Quick Start (Dockerized Production)

### Prerequisites
- Docker & Docker Compose installed.
- A **Google Gemini API Key** (for AI-powered estimation and CAD parsing).

### Setup & Run
1. **Clone the repository.**
2. **Set your API Key**:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   export SECRET_KEY="your-production-secret-key-here"
   ```
3. **Launch the cluster**:
   ```bash
   docker-compose up --build
   ```
4. **Access the application**:
   - **Frontend**: `http://localhost:3005`
   - **Backend API**: `http://localhost:8005/api/v1/core/health/`

---

## 🛠️ Local Development Setup

### 1. Backend (Django + PostgreSQL)
**Requirements**: Python 3.11+, PostgreSQL 15+.

1. Navigate to the backend directory: `cd backend`
2. Create virtual environment & install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Environment Variables** (create a `.env` file):
   ```
   SECRET_KEY=your-local-dev-secret-key
   DATABASE_URL=postgres://postgres:password@localhost:5432/infraredger
   CELERY_BROKER_URL=redis://localhost:6379/0
   GEMINI_API_KEY=your_gemini_key
   DEBUG=True
   ```
4. **Migrations** (standard Django — NOT `migrate_schemas`):
   ```bash
   python manage.py migrate
   ```
5. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```
6. **Load initial data**:
   ```bash
   python manage.py load_initial_data
   ```
7. **Run Server**:
   ```bash
   python manage.py runserver
   ```

### 2. Frontend (React + Vite)
**Requirements**: Node.js 18+.

1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies:
   ```bash
   npm install
   ```
3. **Run Dev Server**:
   ```bash
   npm run dev
   ```
4. **Access**: `http://localhost:5173`

### 3. Background Workers (Celery)
Required for AI processing and DuckDB analytics syncing.

1. Ensure Redis is running: `docker run -d -p 6379:6379 redis:7-alpine`
2. Start Worker (ingestion queue):
   ```bash
   celery -A config worker -Q ingestion -l info --concurrency=2
   ```
3. Start Worker (default queue):
   ```bash
   celery -A config worker -Q default,celery -l info --concurrency=4
   ```

---

## 🏗️ Architecture

### Multi-Tenancy (FK-Based Isolation)
Tenancy is implemented via a `tenant` ForeignKey on every model pointing
to `core.Client`. A `TenantMiddleware` resolves the current tenant from
subdomain or authenticated user. All ViewSets use `TenantScopedViewSetMixin`
to enforce automatic filtering. No `django-tenants` dependency.

### Intelligence Layer (Gemini AI)
- **AutoCAD DXF Parsing**: Extracts structured BOQ items from CAD text.
- **SSR Mapping**: Automatically maps messy Excel imports to the standard schema.
- **Smart Assistant**: "Plain English" search interface for engineers.

### Performance Layer (DuckDB OLAP)
Financial rollups and rate trends use a local DuckDB engine, synchronized
via Celery tasks to avoid blocking PostgreSQL.

### Cost Control
- Per-tenant daily AI cost limits (USD) to prevent credit burn.
- Rate drift detection: automatic flagging of anomalous rate changes (>20%).

---

## 📜 License
Internal Use Only - Proprietary Government Infrastructure Software.
