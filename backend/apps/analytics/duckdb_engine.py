"""
DuckDB Analytics Engine v2 — Thread-Local Isolation.

CHANGELOG v2:
  - Uses threading.local() to cache connections per Gunicorn worker thread.
  - Significantly reduces connection overhead.
  - Registers with Django's request_finished signal to prevent memory leaks.
"""

import os
import duckdb
import logging
import threading
from typing import Optional
from django.core.signals import request_finished
from django.dispatch import receiver

logger = logging.getLogger(__name__)

DUCKDB_PATH = os.environ.get("DUCKDB_PATH", "/data/analytics.duckdb")

# Thread-local storage for DuckDB connections
_local = threading.local()


def get_duckdb_connection(read_only: bool = True) -> duckdb.DuckDBPyConnection:
    """
    Returns a cached DuckDB connection for the current thread.
    Automatically handles initial creation.
    """
    key = "duckdb_ro" if read_only else "duckdb_rw"
    
    if not hasattr(_local, key):
        try:
            os.makedirs(os.path.dirname(DUCKDB_PATH), exist_ok=True)
            # Create file if missing
            if not os.path.exists(DUCKDB_PATH):
                tmp = duckdb.connect(DUCKDB_PATH)
                tmp.close()
            
            conn = duckdb.connect(DUCKDB_PATH, read_only=read_only)
            setattr(_local, key, conn)
            logger.debug("Opened new DuckDB %s connection for thread %s", 
                         "RO" if read_only else "RW", threading.get_ident())
        except Exception as e:
            logger.error("Failed to connect to DuckDB: %s", str(e))
            raise

    return getattr(_local, key)


def get_write_connection():
    """Returns a write-enabled DuckDB connection."""
    return get_duckdb_connection(read_only=False)


@receiver(request_finished)
def close_duckdb_connections(sender, **kwargs):
    """
    Signal handler to close connections at the end of every HTTP request.
    Prevents file handle leaks and memory growth in long-running processes.
    """
    for key in ["duckdb_ro", "duckdb_rw"]:
        if hasattr(_local, key):
            try:
                conn = getattr(_local, key)
                conn.close()
                delattr(_local, key)
                logger.debug("Closed DuckDB connection %s for thread %s", 
                             key, threading.get_ident())
            except Exception as e:
                logger.error("Error closing DuckDB connection: %s", str(e))


class DuckDBAnalyticsEngine:
    """
    High-performance analytics engine using cached thread-local connections.
    """

    def __init__(self, tenant_id):
        self.tenant_id = str(tenant_id)

    def get_budget_vs_actual(self):
        conn = get_duckdb_connection(read_only=True)
        try:
            result = conn.execute("""
                SELECT project_name,
                       SUM(estimated_cost) as budget,
                       SUM(billed_amount) as actual
                FROM project_analytics
                WHERE tenant_id = ?
                GROUP BY project_name
                ORDER BY budget DESC
            """, [self.tenant_id]).fetchall()

            columns = ['project_name', 'budget', 'actual']
            return [dict(zip(columns, row)) for row in result]
        except Exception as e:
            logger.exception("DuckDB Budget Query Error: %s", e)
            raise

    def get_rate_trends(self, category=None):
        conn = get_duckdb_connection(read_only=True)
        try:
            query = """
                WITH yearly_rates AS (
                    SELECT category, year, AVG(rate) as avg_rate
                    FROM ssr_rate_history
                    WHERE tenant_id = ?
                    GROUP BY category, year
                ),
                growth AS (
                    SELECT category, year, avg_rate,
                           LAG(avg_rate) OVER (
                               PARTITION BY category ORDER BY year
                           ) as prev_rate
                    FROM yearly_rates
                )
                SELECT category, year, avg_rate,
                       ((avg_rate - prev_rate) / prev_rate) * 100 as growth_pct
                FROM growth
                WHERE prev_rate IS NOT NULL
            """

            params = [self.tenant_id]
            if category:
                query += " AND category = ?"
                params.append(category)

            result = conn.execute(query, params).fetchall()
            columns = ['category', 'year', 'avg_rate', 'growth_pct']
            return [dict(zip(columns, row)) for row in result]
        except Exception as e:
            logger.exception("DuckDB Trend Query Error: %s", e)
            raise
