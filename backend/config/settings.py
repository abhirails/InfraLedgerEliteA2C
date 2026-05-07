"""
config/settings.py — Production settings.
All django-tenants references REMOVED.
Multi-tenancy is FK-based via core.Client.
"""

import os
import sys
from pathlib import Path
from datetime import timedelta

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

import environ

BASE_DIR = Path(__file__).resolve().parent.parent

# Initialize environ
env = environ.Env(
    DEBUG=(bool, False),
    SECURE_SSL_REDIRECT=(bool, False),
)

# Load .env file from the project root (one level up from backend/)
environ.Env.read_env(os.path.join(BASE_DIR.parent, ".env"))

# ======================================================================
# 1. SECRETS — CRASH if missing in production
# ======================================================================

DEBUG = os.getenv("DEBUG", "True") == "True"

SECRET_KEY = os.getenv("SECRET_KEY") or os.getenv("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = "dev-only-insecure-key-do-not-use-in-production"
    else:
        raise ImproperlyConfigured(
            "SECRET_KEY environment variable is REQUIRED in production. "
            "Set SECRET_KEY or DJANGO_SECRET_KEY."
        )

ALLOWED_HOSTS = os.getenv(
    "ALLOWED_HOSTS", "localhost,127.0.0.1"
).split(",")

# ======================================================================
# 2. DATABASE — PostgreSQL ONLY
# ======================================================================

# Build DATABASE_URL from individual env vars if not provided directly
_db_url = os.getenv("DATABASE_URL")
if not _db_url:
    _db_user = os.getenv("DATABASE_USER", "postgres")
    _db_pass = os.getenv("DATABASE_PASSWORD", "postgres")
    _db_host = os.getenv("DATABASE_HOST", "localhost")
    _db_port = os.getenv("DATABASE_PORT", "5435")
    _db_name = os.getenv("DATABASE_NAME", "elite_z3")  # FIX: consistent lowercase
    _db_url = f"postgres://{_db_user}:{_db_pass}@{_db_host}:{_db_port}/{_db_name}"

DATABASES = {
    "default": dj_database_url.config(
        default=_db_url,
        engine="django.db.backends.postgresql",
        conn_max_age=600,
        conn_health_checks=True,
    )
}

# ======================================================================
# 3. MULTI-TENANCY — FK-based via core.Client
# ======================================================================
# NO django-tenants. We use simple FK-based isolation.
# Every model has tenant = FK(core.Client).
# Every ViewSet filters by request.tenant.

# ======================================================================
# 4. APPLICATIONS
# ======================================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "rest_framework",
    "rest_framework_simplejwt",
    "rest_framework_simplejwt.token_blacklist",
    "corsheaders",
    "django_filters",
    "drf_spectacular",
    # Local apps
    "apps.core",
    "apps.tenant",       # Re-export shim only — no models
    "apps.user",
    "apps.ssr",
    "apps.projects",
    "apps.estimator",
    "apps.workflow",
    "apps.tender",
    "apps.billing",
    "apps.closure",
    "apps.documents",
    "apps.ai_agent",
    "apps.integration",
    "apps.analytics",
    "apps.vision",
    "django_celery_beat",
]

# ... existing code ...

# ======================================================================
# 12. CELERY BEAT SCHEDULE
# ======================================================================

from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    # Expire stale AI reservations every 5 minutes
    "expire-stale-ai-reservations": {
        "task": "apps.ai_agent.tasks.cleanup_stale_ai_reservations",
        "schedule": crontab(minute="*/5"),
        "options": {"queue": "default"},
    },
    # Sync analytics to DuckDB every hour
    "sync-analytics-to-duckdb": {
        "task": "apps.analytics.tasks.sync_analytics_to_duckdb",
        "schedule": crontab(minute=0),
        "options": {"queue": "default"},
    },
    # Sync SSR rates to DuckDB every 6 hours
    "sync-ssr-rates-to-duckdb": {
        "task": "apps.analytics.tasks.sync_ssr_rates_to_duckdb",
        "schedule": crontab(minute=0, hour="*/6"),
        "options": {"queue": "default"},
    },
}

MIDDLEWARE = [
    # CORS must be FIRST
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Tenant resolution — AFTER auth so we can use user.tenant
    "config.middleware.TenantMiddleware",
]

ROOT_URLCONF = "config.urls"

AUTH_USER_MODEL = "user.User"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ======================================================================
# 5. REST FRAMEWORK — GLOBAL DEFAULTS
# ======================================================================

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.LimitOffsetPagination",
    "PAGE_SIZE": 50,
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "EXCEPTION_HANDLER": "apps.core.exceptions.custom_exception_handler",
}

# JWT
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=8),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}

# ======================================================================
# 6. CORS
# ======================================================================

CORS_ALLOWED_ORIGINS = os.getenv(
    "CORS_ALLOWED_ORIGINS",
    "http://localhost:3005,http://localhost:5173,http://127.0.0.1:3005",
).split(",")
CORS_ALLOW_CREDENTIALS = True

# ======================================================================
# 7. CELERY — Aligned with Docker worker queues
# ======================================================================

_redis_host = os.getenv("REDIS_HOST", "localhost")
_redis_port = os.getenv("REDIS_PORT", "6379")
_redis_url = f"redis://{_redis_host}:{_redis_port}/0"

CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", _redis_url)
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", _redis_url)

CELERY_TASK_ROUTES = {
    # Heavy tasks → ingestion queue (celery-ingestion worker)
    "apps.ssr.tasks.ingestion_tasks.process_ssr_upload": {"queue": "ingestion"},
    "apps.ssr.tasks.ingestion_tasks.ai_semantic_reconstruction": {"queue": "ingestion"},
    "apps.ssr.tasks.ingestion_tasks.build_file_dataset_task": {"queue": "ingestion"},
    "apps.documents.tasks.process_document_pipeline": {"queue": "ingestion"},
    "apps.vision.tasks.process_site_capture": {"queue": "ingestion"},
    "apps.vision.tasks.generate_auto_dpr": {"queue": "ingestion"},
    # Everything else → default queue (celery-default worker)
    "apps.analytics.tasks.sync_analytics_to_duckdb": {"queue": "default"},
    "apps.analytics.tasks.sync_ssr_rates_to_duckdb": {"queue": "default"},
}

CELERY_TASK_DEFAULT_QUEUE = "default"
CELERY_TASK_ACKS_LATE = True
CELERY_TASK_REJECT_ON_WORKER_LOST = True
CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
CELERY_BROKER_CONNECTION_MAX_RETRIES = None
CELERY_BROKER_HEARTBEAT = 10
CELERY_BROKER_POOL_LIMIT = None
CELERY_WORKER_CANCEL_LONG_RUNNING_TASKS_ON_CONNECTION_LOSS = True

AI_DATASET_CLASSIFICATION_ENABLED = os.getenv(
    "AI_DATASET_CLASSIFICATION_ENABLED",
    "False"
).lower() == "true"

# ======================================================================
# 8. DUCKDB
# ======================================================================

DUCKDB_PATH = os.getenv(
    "DUCKDB_PATH", str(BASE_DIR / "data" / "analytics.duckdb")
)

# ======================================================================
# 9. AI / GEMINI
# ======================================================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# ======================================================================
# 10. FERNET (for field-level encryption)
# ======================================================================

FERNET_KEY = os.getenv("FERNET_KEY", "")

# ======================================================================
# 11. SECURITY HARDENING (production only)
# ======================================================================

# Only enable SSL redirect if we're behind an HTTPS proxy that sets
# the X-Forwarded-Proto header. In Docker without HTTPS termination,
# this would break healthchecks and API access.
if not DEBUG:
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = "DENY"
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    # Only redirect to HTTPS if the proxy tells us the original
    # request was HTTPS. This prevents infinite redirect loops
    # when running in Docker without TLS termination.
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = os.getenv("SECURE_SSL_REDIRECT", "False") == "True"

    # FIX: Exempt health endpoint from SSL redirect so Docker works
    SECURE_REDIRECT_EXEMPT = [
        r"^api/v1/core/health/$",
    ]

    # HSTS only if SSL redirect is active
    if SECURE_SSL_REDIRECT:
        SECURE_HSTS_SECONDS = 31536000
        SECURE_HSTS_INCLUDE_SUBDOMAINS = True
        SECURE_HSTS_PRELOAD = True
# ======================================================================
# 12. LOGGING
# ======================================================================

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": os.getenv("DJANGO_LOG_LEVEL", "INFO"),
            "propagate": False,
        },
        "apps": {
            "handlers": ["console"],
            "level": "DEBUG" if DEBUG else "INFO",
            "propagate": False,
        },
    },
}
