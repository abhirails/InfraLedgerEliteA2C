import os
import django
import sys

# Add backend to sys.path
sys.path.append('/home/abhay/ZAI/Z3.1/backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.db import connections
from django.db.utils import OperationalError

db_conn = connections['default']
try:
    db_conn.cursor()
    print("Database connection successful!")
except OperationalError as e:
    print(f"Database connection failed: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
