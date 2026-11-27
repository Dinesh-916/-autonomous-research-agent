import sqlite3
from datetime import datetime

DB_PATH = "research_logs.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agent_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            target_role TEXT,
            research_summary TEXT,
            outreach_email TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_run(company_name: str, target_role: str, summary: str, email: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_runs (company_name, target_role, research_summary, outreach_email, created_at) VALUES (?, ?, ?, ?, ?)",
        (company_name, target_role, summary, email, datetime.utcnow().isoformat())
    )
    conn.commit()
    conn.close()

def get_recent_runs(limit: int = 5):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT company_name, target_role, research_summary, outreach_email, created_at FROM agent_runs ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [
        {
            "company_name": r[0],
            "target_role": r[1],
            "research_summary": r[2],
            "outreach_email": r[3],
            "created_at": r[4]
        }
        for r in rows
    ]
