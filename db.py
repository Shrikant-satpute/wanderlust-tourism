"""Database layer for the Tourism Management Website.

Two backends, selected automatically by environment:

* Local (class demo)  -> a plain SQLite file (database/tourism.db). Fully offline.
* Vercel (cloud)      -> Turso (libSQL, SQLite-compatible) when TURSO_DATABASE_URL
                         is set. Writes persist because Vercel's own filesystem
                         is read-only.

The rest of the app calls query()/execute() and doesn't care which backend is
active — both return dict-like rows, so templates use row['col'] either way.
"""

import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "tourism.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
SEED_PATH = os.path.join(BASE_DIR, "database", "seed.sql")

TURSO_URL = os.environ.get("TURSO_DATABASE_URL")
TURSO_TOKEN = os.environ.get("TURSO_AUTH_TOKEN")
USE_TURSO = bool(TURSO_URL)

_turso_client = None


def _get_turso():
    global _turso_client
    if _turso_client is None:
        import libsql_client
        # Use the HTTP transport (more reliable on serverless than WebSocket):
        # libsql:// -> https:// makes libsql-client talk hrana-over-HTTP.
        url = TURSO_URL
        if url.startswith("libsql://"):
            url = "https://" + url[len("libsql://"):]
        _turso_client = libsql_client.create_client_sync(
            url=url, auth_token=TURSO_TOKEN
        )
    return _turso_client


# ------------------------------------------------------------------ queries ----
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def query(sql, params=(), one=False):
    """Run a SELECT and return dict-like rows (or a single row when one=True)."""
    if USE_TURSO:
        rs = _get_turso().execute(sql, list(params))
        rows = [dict(zip(rs.columns, r)) for r in rs.rows]
        return (rows[0] if rows else None) if one else rows

    conn = get_connection()
    cur = conn.execute(sql, params)
    rows = cur.fetchall()
    conn.close()
    if one:
        return rows[0] if rows else None
    return rows


def execute(sql, params=()):
    """Run an INSERT/UPDATE/DELETE and commit."""
    if USE_TURSO:
        _get_turso().execute(sql, list(params))
        return

    conn = get_connection()
    conn.execute(sql, params)
    conn.commit()
    conn.close()


def init_db():
    """Create tables and seed sample data on first run (LOCAL SQLite only).

    On Turso the schema + seed are provisioned once with seed_turso.py, so this
    is a no-op there (Vercel's filesystem is read-only anyway).
    """
    if USE_TURSO:
        return

    from werkzeug.security import generate_password_hash

    conn = get_connection()
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        conn.executescript(f.read())

    count = conn.execute("SELECT COUNT(*) FROM destinations").fetchone()[0]
    if count == 0:
        with open(SEED_PATH, encoding="utf-8") as f:
            conn.executescript(f.read())

    admin = conn.execute(
        "SELECT 1 FROM users WHERE email = ?", ("admin@wanderlust.com",)
    ).fetchone()
    if not admin:
        conn.execute(
            "INSERT INTO users (name, email, password_hash, is_admin) VALUES (?, ?, ?, 1)",
            ("Admin", "admin@wanderlust.com", generate_password_hash("admin123")),
        )

    conn.commit()
    conn.close()
