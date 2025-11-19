import sqlite3
from pathlib import Path
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

DB_PATH = Path(settings.DB_PATH)

def get_connection():
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    try:
        c = conn.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            due_date TEXT DEFAULT NULL,
            status TEXT DEFAULT 'pending',
            created_at TEXT DEFAULT (datetime('now')),
            updated_at TEXT DEFAULT (datetime('now'))
        );
        """)
        conn.commit()
        logger.info("Initialized DB and ensured tasks table exists at %s", DB_PATH)
    finally:
        conn.close()

def fetch_all_tasks():
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks ORDER BY id DESC")
        rows = [dict(r) for r in cur.fetchall()]
        return rows
    finally:
        conn.close()

def fetch_task(task_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def create_task(title, description=None, due_date=None, status="pending"):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO tasks (title, description, due_date, status, created_at, updated_at) VALUES (?, ?, ?, ?, datetime('now'), datetime('now'))",
            (title, description or "", due_date, status)
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()

def update_task(task_id, title=None, description=None, due_date=None, status=None):
    conn = get_connection()
    try:
        cur = conn.cursor()
        # Build dynamic set
        fields = []
        params = []
        if title is not None:
            fields.append("title = ?"); params.append(title)
        if description is not None:
            fields.append("description = ?"); params.append(description)
        if due_date is not None:
            fields.append("due_date = ?"); params.append(due_date)
        if status is not None:
            fields.append("status = ?"); params.append(status)
        if not fields:
            return False
        fields.append("updated_at = datetime('now')")
        sql = f"UPDATE tasks SET {', '.join(fields)} WHERE id = ?"
        params.append(task_id)
        cur.execute(sql, params)
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()

def delete_task(task_id):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()
