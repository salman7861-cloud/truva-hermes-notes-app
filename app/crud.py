"""Create / read / delete helpers for notes. Pure SQLite, no ORM."""

from .ai_summary import summarize_one
from .database import get_conn


def _with_summary(row) -> dict:
    d = dict(row)
    d["summary"] = summarize_one(d.get("content") or "")
    return d


def create_note(title: str, content: str) -> dict:
    conn = get_conn()
    try:
        cur = conn.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)", (title, content)
        )
        conn.commit()
        note_id = cur.lastrowid
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return _with_summary(row)
    finally:
        conn.close()


def list_notes() -> list[dict]:
    conn = get_conn()
    try:
        rows = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
        return [_with_summary(r) for r in rows]
    finally:
        conn.close()


def delete_note(note_id: int) -> bool:
    """Return True if a note was deleted, False if it did not exist."""
    conn = get_conn()
    try:
        cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()
