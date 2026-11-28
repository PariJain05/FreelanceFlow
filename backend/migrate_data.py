
import sqlite3
from database import get_db_connection

SQLITE_DB = "freelanceflow.db"

def migrate_data():
    # Read original SQLite database
    sqlite_conn = sqlite3.connect(
        f"file:{SQLITE_DB}?mode=ro",
        uri=True
    )
    sqlite_conn.row_factory = sqlite3.Row

    neon_conn = get_db_connection()

    try:
        # Check that Neon tables are empty
        tables = ["clients", "projects", "tasks", "payments"]

        for table in tables:
            result = neon_conn.execute(
                f"SELECT COUNT(*) AS count FROM {table}"
            ).fetchone()

            if result["count"] > 0:
                raise RuntimeError(
                    f"Neon table '{table}' is not empty. Migration stopped."
                )

        # Copy records in foreign-key order
        for table in tables:
            rows = sqlite_conn.execute(
                f"SELECT * FROM {table}"
            ).fetchall()

            if rows:
                columns = rows[0].keys()
                column_names = ", ".join(columns)
                placeholders = ", ".join(["%s"] * len(columns))

                sql = (
                    f"INSERT INTO {table} ({column_names}) "
                    f"VALUES ({placeholders})"
                )

                for row in rows:
                    neon_conn.execute(sql, tuple(row))

            print(f"{table}: {len(rows)} records copied")

        # Reset ID sequences so future records get new IDs
        for table in tables:
            neon_conn.execute(f"""
                SELECT setval(
                    pg_get_serial_sequence('public.{table}', 'id'),
                    COALESCE((SELECT MAX(id) FROM {table}), 1),
                    EXISTS (SELECT 1 FROM {table})
                )
            """)

        neon_conn.commit()
        print("\nMigration completed successfully!")

    except Exception:
        neon_conn.rollback()
        raise

    finally:
        sqlite_conn.close()
        neon_conn.close()


if __name__ == "__main__":
    migrate_data()
