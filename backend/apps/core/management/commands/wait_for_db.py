"""
Wait for database to be available.
Used in Docker entrypoint to ensure DB is ready before migrations.
"""

import time
from django.core.management.base import BaseCommand
from django.db import connections
from django.db.utils import OperationalError


class Command(BaseCommand):
    help = "Wait for database connection"

    def add_arguments(self, parser):
        parser.add_argument("--timeout", type=int, default=60)

    def handle(self, *args, **options):
        timeout = options["timeout"]
        self.stdout.write("Waiting for database...")
        start = time.time()

        while True:
            try:
                connection = connections["default"]
                connection.ensure_connection()
                self.stdout.write(self.style.SUCCESS("Database available!"))
                return
            except OperationalError:
                elapsed = time.time() - start
                if elapsed > timeout:
                    self.stdout.write(self.style.ERROR("Database connection timed out!"))
                    raise

                self.stdout.write(
                    f"Database unavailable, waiting... "
                    f"({int(elapsed)}s/{timeout}s)",
                    ending="\r",
                )
                time.sleep(1)
