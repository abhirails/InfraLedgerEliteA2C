import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# FIX: Use core.Client instead of tenant shim
from apps.core.models import Client
from apps.user.models import User

# Create tenant — use Client with all required fields
tenant, created = Client.objects.get_or_create(
    schema_name='public',
    defaults={
        'name': 'Default Organization',
        'is_default': True,
        'is_active': True,
        'tier': 'enterprise',
        'daily_ai_cost_limit': 500.00,
    }
)

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123', tenant=tenant)
    print("Superuser created")
else:
    print("Superuser already exists")
