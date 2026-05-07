"""
InfraLedger Elite — DB Provisioning Utility (Python version)

Handles database creation and permission granting for the 
production-hardened multi-tenant system.
"""

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

def setup_database():
    load_dotenv()
    
    db_name = os.getenv("DATABASE_NAME", "elite_Z3")
    db_user = os.getenv("DATABASE_USER", "postgres")
    db_pass = os.getenv("DATABASE_PASSWORD", "postgres")
    db_host = os.getenv("DATABASE_HOST", "localhost")
    db_port = os.getenv("DATABASE_PORT", "5435")

    print(f"🚀 Provisioning database: {db_name} on {db_host}")

    try:
        # Connect to default 'postgres' database to create the new one
        conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password=db_pass,
            host=db_host,
            port=db_port
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()

        # Check if database exists
        cur.execute(f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s", (db_name,))
        exists = cur.fetchone()
        
        if not exists:
            print(f"Creating database {db_name}...")
            cur.execute(f"CREATE DATABASE {db_name}")
        else:
            print(f"Database {db_name} already exists.")

        cur.close()
        conn.close()

        # Connect to the target database to grant permissions
        conn = psycopg2.connect(
            dbname=db_name,
            user="postgres",
            password=db_pass,
            host=db_host,
            port=db_port
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()

        print(f"🔐 Granting all permissions to user: {db_user}")
        
        # Grant permissions
        cur.execute(f"GRANT ALL PRIVILEGES ON DATABASE {db_name} TO {db_user}")
        cur.execute(f"GRANT ALL ON SCHEMA public TO {db_user}")
        cur.execute(f"ALTER DATABASE {db_name} OWNER TO {db_user}")
        
        # Ensure user can manage extensions and sequences (for the new hardening models)
        cur.execute(f"ALTER USER {db_user} CREATEDB")

        print("✨ Database setup successful.")
        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Error during setup: {e}")
        exit(1)

if __name__ == "__main__":
    setup_database()
