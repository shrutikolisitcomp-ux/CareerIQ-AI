import sqlite3
import pandas as pd
from datetime import datetime

DB = "careeriq.db"

def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tool TEXT, score REAL, created_at TEXT)""")

def log_activity(tool, score=None):
    with sqlite3.connect(DB) as conn:
        conn.execute("INSERT INTO activity (tool, score, created_at) VALUES (?,?,?)",
                     (tool, score, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

def get_activity():
    with sqlite3.connect(DB) as conn:
        return pd.read_sql("SELECT * FROM activity", conn)