"""One-time seeder for the Turso (cloud) database.

Run this ONCE locally after creating your Turso database, with the credentials
exported so it knows where to write:

    # PowerShell
    $env:TURSO_DATABASE_URL="libsql://your-db.turso.io"
    $env:TURSO_AUTH_TOKEN="your-token"
    python seed_turso.py

    # Git Bash
    TURSO_DATABASE_URL="libsql://your-db.turso.io" TURSO_AUTH_TOKEN="your-token" python seed_turso.py

It creates the tables, loads the sample India destinations / packages / hotels,
and adds the default admin account (admin@wanderlust.com / admin123).
Safe to re-run: it only seeds data when the tables are empty.
"""

import os
import sys

from werkzeug.security import generate_password_hash

import db

if not db.USE_TURSO:
    sys.exit("TURSO_DATABASE_URL is not set — nothing to seed. See the docstring above.")


def statements_from(path):
    """Split a .sql file into individual statements (comments stripped)."""
    with open(path, encoding="utf-8") as f:
        lines = [ln for ln in f.read().splitlines() if not ln.strip().startswith("--")]
    text = "\n".join(lines)
    return [s.strip() for s in text.split(";") if s.strip()]


def main():
    client = db._get_turso()

    print("Creating schema...")
    for stmt in statements_from(db.SCHEMA_PATH):
        client.execute(stmt)

    count = client.execute("SELECT COUNT(*) FROM destinations").rows[0][0]
    if count == 0:
        print("Seeding destinations / packages / hotels...")
        for stmt in statements_from(db.SEED_PATH):
            client.execute(stmt)
    else:
        print(f"Destinations already present ({count}); skipping seed data.")

    admin = client.execute(
        "SELECT 1 FROM users WHERE email = ?", ["admin@wanderlust.com"]
    ).rows
    if not admin:
        print("Creating admin account...")
        client.execute(
            "INSERT INTO users (name, email, password_hash, is_admin) VALUES (?, ?, ?, 1)",
            ["Admin", "admin@wanderlust.com", generate_password_hash("admin123")],
        )
    else:
        print("Admin account already exists; skipping.")

    dests = client.execute("SELECT COUNT(*) FROM destinations").rows[0][0]
    pkgs = client.execute("SELECT COUNT(*) FROM packages").rows[0][0]
    hotels = client.execute("SELECT COUNT(*) FROM hotels").rows[0][0]
    print(f"Done. Turso now has {dests} destinations, {pkgs} packages, {hotels} hotels.")


if __name__ == "__main__":
    main()
