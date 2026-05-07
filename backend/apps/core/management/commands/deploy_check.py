"""
Pre-deployment health check.
Run before rolling out a new version to verify all dependencies.
"""

from django.core.management.base import BaseCommand
from django.db import connection
from django.conf import settings
import sys


class Command(BaseCommand):
    help = "Run pre-deployment health checks"

    def handle(self, *args, **options):
        self.stdout.write("🔍 Running deployment checks...")
        errors = []

        # 1. Database connection
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            self.stdout.write(self.style.SUCCESS("  ✅ Database: connected"))
        except Exception as e:
            errors.append(f"Database: {e}")
            self.stdout.write(self.style.ERROR(f"  ❌ Database: {e}"))

        # 2. Redis connection
        try:
            import redis
            r = redis.from_url(settings.CELERY_BROKER_URL, socket_connect_timeout=5)
            r.ping()
            self.stdout.write(self.style.SUCCESS("  ✅ Redis: connected"))
        except Exception as e:
            errors.append(f"Redis: {e}")
            self.stdout.write(self.style.ERROR(f"  ❌ Redis: {e}"))

        # 3. Migrations
        try:
            from django.core.management import call_command
            from io import StringIO
            out = StringIO()
            call_command("showmigrations", "--list", stdout=out)
            output = out.getvalue()
            if "[X]" not in output or "[ ]" in output:
                self.stdout.write(
                    self.style.WARNING("  ⚠️  Migrations: pending migrations detected")
                )
            else:
                self.stdout.write(self.style.SUCCESS("  ✅ Migrations: all applied"))
        except Exception as e:
            errors.append(f"Migrations check: {e}")

        # 4. Required settings
        if not settings.SECRET_KEY or settings.SECRET_KEY.startswith("dev-only"):
            errors.append("SECRET_KEY not properly configured for production")
            self.stdout.write(self.style.ERROR("  ❌ SECRET_KEY: using dev default"))
        else:
            self.stdout.write(self.style.SUCCESS("  ✅ SECRET_KEY: configured"))

        # 5. DuckDB path writable
        try:
            import os
            duckdb_dir = os.path.dirname(settings.DUCKDB_PATH)
            os.makedirs(duckdb_dir, exist_ok=True)
            test_file = os.path.join(duckdb_dir, ".write_test")
            with open(test_file, "w") as f:
                f.write("test")
            os.remove(test_file)
            self.stdout.write(self.style.SUCCESS("  ✅ DuckDB path: writable"))
        except Exception as e:
            errors.append(f"DuckDB path: {e}")
            self.stdout.write(self.style.ERROR(f"  ❌ DuckDB path: {e}"))

        # 6. Celery worker connectivity
        try:
            from celery import current_app
            insp = current_app.control.inspect(timeout=5)
            active = insp.active()
            if active:
                self.stdout.write(
                    self.style.SUCCESS(f"  ✅ Celery: {len(active)} workers online")
                )
            else:
                self.stdout.write(self.style.WARNING("  ⚠️  Celery: no workers detected"))
        except Exception:
            self.stdout.write(self.style.WARNING("  ⚠️  Celery: could not check workers"))

        # Summary
        self.stdout.write("")
        if errors:
            self.stdout.write(self.style.ERROR(f"❌ {len(errors)} deployment check(s) FAILED"))
            for err in errors:
                self.stdout.write(self.style.ERROR(f"   - {err}"))
            sys.exit(1)
        else:
            self.stdout.write(self.style.SUCCESS("✅ All deployment checks passed"))
