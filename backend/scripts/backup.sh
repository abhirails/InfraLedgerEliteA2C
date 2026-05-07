#!/bin/bash
set -euo pipefail

# Configuration
BACKUP_DIR="${BACKUP_DIR:-/backups}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
DB_NAME="${POSTGRES_DB:-infraredger}"
DB_USER="${POSTGRES_USER:-infraredger}"
DB_HOST="${DATABASE_HOST:-db}"
RETENTION_DAYS="${RETENTION_DAYS:-30}"

mkdir -p "$BACKUP_DIR"

echo "🔄 Starting backup: $TIMESTAMP"

# 1. PostgreSQL backup
echo "  📦 Backing up PostgreSQL..."
PGPASSWORD="${POSTGRES_PASSWORD:-password}" pg_dump \
    -h "$DB_HOST" \
    -U "$DB_USER" \
    -d "$DB_NAME" \
    --no-owner \
    --no-privileges \
    --format=custom \
    --compress=9 \
    -f "$BACKUP_DIR/db_${TIMESTAMP}.dump"

echo "  ✅ Database backup: db_${TIMESTAMP}.dump"

# 2. DuckDB backup
echo "  📦 Backing up DuckDB..."
if [ -f /data/analytics.duckdb ]; then
    cp /data/analytics.duckdb "$BACKUP_DIR/analytics_${TIMESTAMP}.duckdb"
    echo "  ✅ DuckDB backup: analytics_${TIMESTAMP}.duckdb"
else
    echo "  ⚠️  No DuckDB file found"
fi

# 3. Media files backup
echo "  📦 Backing up media files..."
if [ -d /app/media ]; then
    tar -czf "$BACKUP_DIR/media_${TIMESTAMP}.tar.gz" -C /app media/
    echo "  ✅ Media backup: media_${TIMESTAMP}.tar.gz"
else
    echo "  ⚠️  No media directory found"
fi

# 4. Cleanup old backups
echo "  🧹 Cleaning up backups older than $RETENTION_DAYS days..."
find "$BACKUP_DIR" -name "*.dump" -mtime +$RETENTION_DAYS -delete
find "$BACKUP_DIR" -name "*.duckdb" -mtime +$RETENTION_DAYS -delete
find "$BACKUP_DIR" -name "*.tar.gz" -mtime +$RETENTION_DAYS -delete

TOTAL_SIZE=$(du -sh "$BACKUP_DIR" | cut -f1)
echo "✅ Backup complete. Total backup size: $TOTAL_SIZE"
