"""SQLite storage."""
import sqlite3
from contextlib import closing

from models import ComplaintResult

DB_PATH = "maintenance.db"


def save(result: ComplaintResult, path: str = DB_PATH) -> int:
    with closing(sqlite3.connect(path)) as conn, conn:  # commits, then closes
        conn.execute("""CREATE TABLE IF NOT EXISTS maintenance_complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            method TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP)""")
        cursor = conn.execute(
            "INSERT INTO maintenance_complaints (complaint, category, priority, method) "
            "VALUES (?, ?, ?, ?)",  # parameters prevent SQL injection
            (result.complaint, result.category, result.priority, result.method))
        return cursor.lastrowid
