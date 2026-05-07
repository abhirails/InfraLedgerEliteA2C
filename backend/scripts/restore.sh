#!/bin/bash
set -euo pipefail

if [ $# -lt 1 ]; then
    echo "Usage: $0 <backup_timestamp>"
    echo "Example: $0 20260104_120000"
    exit 1
fi

TIMESTAMP="$1"
BACKUP_DIR="${BACKUP_DIR:-/backups}"
DB_NAME="${POSTGRES_DB:-infraredger}"
DB_USER="${POSTGRES_USER:-infraredger}"
DB_HOST="${DATABASE_HOST:-db}"

echo "🔄 Starting restore from backup: $TIMESTAMP"

# 1. Restore PostgreSQL
DB_FILE="$BACKUP_DIR/db_${TIMESTAMP}.dump"
if [ -f "$DB_FILE" ]; then
    echo "  📦 Restoring PostgreSQL..."
    PGPASSWORD="${POSTGRES_PASSWORD:-password}" pg_restore \
        -h "$DB_HOST" \
        -U "$DB_USER" \
        -d "$DB_NAME" \
        --no-owner \
        --no-privileges \
        --clean \
        --if-exists \
        "$DB_FILE"
    echo "  ✅ Database restored"
else
    echo "  ❌ Database backup not found: $DB_FILE"
    exit 1
fi

# 2. Restore DuckDB
DUCKDB_FILE="$BACKUP_DIR/analytics_${TIMESTAMP}.duckdb"
if [ -f "$DUCKDB_FILE" ]; then
    echo "  📦 Restoring DuckDB..."
    cp "$DUCKDB_FILE" /data/analytics.duckdb
    echo "  ✅ DuckDB restored"
else
    echo "  ⚠️  DuckDB backup not found"
fi

# 3. Restore media files
MEDIA_FILE="$BACKUP_DIR/media_${TIMESTAMP}.tar.gz"
if [ -f "$MEDIA_FILE" ]; then
    echo "  📦 Restoring media files..."
    tar -xzf "$MEDIA_FILE" -C /app
    echo "  ✅ Media files restored"
else
    echo "  ⚠️  Media backup not found"
fi

echo "✅ Restore complete"
