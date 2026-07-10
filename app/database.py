"""SQLite setup for the Truva Notes App.

The DB file lives at the project root by default (notes.db). Tests can
point the app at a throwaway database by setting the NOTES_DB_PATH
environment variable before importing this module (see conftest.py).
"""

import os
import sqlite3

DB_PATH = os.environ.get("NOTES_DB_PATH") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "notes.db"
)


def get_conn():
    """Return a SQLite connection with rows accessible like dicts."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the notes table if it does not already exist."""
    conn = get_conn()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()
    finally:
        conn.close()
