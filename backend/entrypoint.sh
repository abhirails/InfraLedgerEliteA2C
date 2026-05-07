#!/bin/bash
set -e

echo "🚀 Starting InfraLedger Elite A2C"

# Wait for database
python manage.py wait_for_db --timeout 60

# Run migrations
echo "📦 Running migrations..."
python manage.py migrate --noinput

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput 2>/dev/null || true

# Start the application
echo "✅ Starting: $@"
exec "$@"
