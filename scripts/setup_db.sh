#!/bin/bash
# scripts/setup_db.sh
# 
# InfraLedger Elite — Database Provisioning Script
# ════════════════════════════════════════════════
# 
# This script initializes the PostgreSQL database and sets up the 
# high-privilege administrative user required for multi-tenant schema
# management and atomic budget semaphores.

set -e

# Load environment variables if .env exists
if [ -f .env ]; then
    export $(grep -v '^#' .env | xargs)
fi

DB_NAME=${DATABASE_NAME:-"elite_Z3"}
DB_NAME=$(echo "$DB_NAME" | tr '[:upper:]' '[:lower:]')
DB_USER=${DATABASE_USER:-"postgres"}
DB_PASS=${DATABASE_PASSWORD:-"postgres"}
DB_HOST=${DATABASE_HOST:-"localhost"}
DB_PORT=${DATABASE_PORT:-"5435"}

echo "🚀 Initializing InfraLedger Elite Database: $DB_NAME on port $DB_PORT"

# Create the database if it doesn't exist
# We use the 'postgres' user to create the database initially
PGPASSWORD=$DB_PASS psql -h $DB_HOST -p $DB_PORT -U postgres -tc "SELECT 1 FROM pg_database WHERE datname = '$DB_NAME'" | grep -q 1 || \
PGPASSWORD=$DB_PASS psql -h $DB_HOST -p $DB_PORT -U postgres -c "CREATE DATABASE $DB_NAME;"

echo "✅ Database '$DB_NAME' verified."

# Grant permissions (adjust as needed for security hardening)
echo "🔐 Granting full administrative permissions to user '$DB_USER'..."

PGPASSWORD=$DB_PASS psql -h $DB_HOST -p $DB_PORT -U postgres -d "$DB_NAME" <<EOF
-- Grant connect and create permissions on the database
GRANT ALL PRIVILEGES ON DATABASE "$DB_NAME" TO "$DB_USER";

-- Ensure user can create schemas (needed for tenant isolation)
GRANT ALL ON SCHEMA public TO "$DB_USER";
ALTER DATABASE "$DB_NAME" OWNER TO "$DB_USER";

-- Optional: If using custom schemas for tenants, ensure the user has global creation rights
ALTER USER "$DB_USER" CREATEDB;
EOF

echo "✨ Database setup complete."
echo "👉 You can now run: python backend/manage.py migrate"
