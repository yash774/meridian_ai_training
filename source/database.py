import sqlite3
from pathlib import Path

DB_PATH = Path("data/finance.db")

def get_conn():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS finance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        answer TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_chat(q, a):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO finance (question, answer) VALUES (?, ?)",
        (q, a)
    )

    conn.commit()
    conn.close()