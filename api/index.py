"""Vercel serverless entry point.

Vercel looks for a WSGI `app` object inside the /api folder. We import the
Flask app from the project root so the same code powers both local and cloud.

NOTE: On Vercel the local SQLite file is read-only, so writes (bookings) will
not persist there. We will switch db.py to Turso (cloud SQLite) in the deploy
step — that's the next phase after the local demo is approved.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: E402

# Vercel's Python runtime serves this WSGI callable.
