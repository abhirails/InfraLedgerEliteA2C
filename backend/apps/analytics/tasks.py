"""
apps/analytics/tasks.py

DuckDB sync tasks using FK-based tenancy (core.Client).
NO django-tenants imports. Iterates Client rows directly.
"""

from celery import shared_task
import duckdb
import os
import logging
from decimal import Decimal

logger = logging.getLogger(__name__)


@shared_task(queue="default")
def sync_analytics_to_duckdb():
    from apps.core.models import Client
    from apps.tender.models import Tender
    from apps.estimator.models import ProjectEstimate
    from apps.analytics.duckdb_engine import get_write_connection

    conn = get_write_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS project_analytics (
                tenant_id VARCHAR,
                project_name VARCHAR,
                estimated_cost DOUBLE,
                billed_amount DOUBLE
            )
        """)

        for tenant in Client.objects.filter(is_active=True):
            estimates = ProjectEstimate.objects.filter(tenant=tenant)
            for est in estimates.filter(status__in=["approved", "locked"]):
                conn.execute(
                    "DELETE FROM project_analytics WHERE tenant_id = ? AND project_name = ?",
                    [str(tenant.id), est.title],
                )
                conn.execute(
                    """
                    INSERT INTO project_analytics
                    (tenant_id, project_name, estimated_cost, billed_amount)
                    VALUES (?, ?, ?, ?)
                    """,
                    [
                        str(tenant.id),
                        est.title,
                        float(est.net_amount or 0),
                        0.0,
                    ],
                )
    finally:
        conn.close()

    logger.info("DuckDB analytics sync completed.")


@shared_task(queue="default")
def sync_ssr_rates_to_duckdb():
    """
    Syncs SSR item historical rates from all tenants to DuckDB for trend analysis.
    Uses core.Client for tenant iteration (NOT django-tenants).
    """
    from apps.core.models import Client
    from apps.ssr.models import SSRItem

    db_path = os.environ.get("DUCKDB_PATH", "/data/analytics.duckdb")

    all_data = []

    for tenant in Client.objects.filter(is_active=True):
        items = SSRItem.objects.filter(
            tenant=tenant,
            version__status="active",
        ).select_related("version")

        for item in items:
            all_data.append({
                "tenant_id": str(tenant.id),
                "item_code": item.item_code,
                "rate": float(item.rate) if item.rate else 0.0,
                "year": (
                    item.version.effective_from.year
                    if item.version.effective_from
                    else 0
                ),
                "category": item.category or "",
            })

    if not all_data:
        logger.info("No SSR rate data to sync.")
        return "No data to sync"

    import pandas as pd

    df = pd.DataFrame(all_data)
    conn = duckdb.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS ssr_rate_history (
            tenant_id VARCHAR,
            item_code VARCHAR,
            rate DOUBLE,
            year INTEGER,
            category VARCHAR
        )
    """)

    # Replace all data for the tenants we just synced
    synced_tenants = list(set(d["tenant_id"] for d in all_data))
    if synced_tenants:
        placeholders = ", ".join(["?"] * len(synced_tenants))
        conn.execute(
            f"DELETE FROM ssr_rate_history WHERE tenant_id IN ({placeholders})",
            synced_tenants,
        )

    conn.execute("INSERT INTO ssr_rate_history SELECT * FROM df")

    conn.close()
    logger.info("Synced %d rate records to DuckDB.", len(all_data))
    return f"Synced {len(all_data)} rate records to DuckDB"
