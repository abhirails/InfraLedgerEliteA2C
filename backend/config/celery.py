"""
Celery configuration.

All task routing is handled by CELERY_TASK_ROUTES in settings.py.
This file must NOT override those routes with different queue names.
"""

import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config")

# Read ALL config from Django settings, including task_routes.
# The namespace='CELERY' means settings like CELERY_BROKER_URL are read.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks in all installed apps
app.autodiscover_tasks()

# Explicitly import task modules for reliable registration
app.conf.imports = (
    "apps.ssr.tasks.ingestion_tasks",
)
