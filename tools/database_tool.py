import sqlite3
from datetime import datetime

DB_PATH = "app.db"

def _init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

_init_db()

def save_note(content: str) -> str:
    """Save a note into the database."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO notes (content, created_at) VALUES (?, ?)",
        (content, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()
    return f"Note saved: {content}"

def list_notes() -> str:
    """List all saved notes."""
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT id, content FROM notes").fetchall()
    conn.close()
    if not rows:
        return "No notes found."
    return "\n".join([f"{r[0]}: {r[1]}" for r in rows])