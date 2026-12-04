"""SQLite database connection and initialization."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / 'users.sqlite3'


def connect(db_path=None):
    """Connect to database and ensure user table exists."""
    path = db_path or DB_PATH
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute(
        'CREATE TABLE IF NOT EXISTS users ('
        'id INTEGER PRIMARY KEY AUTOINCREMENT, '
        'name TEXT NOT NULL, '
        'email TEXT UNIQUE NOT NULL, '
        'age INTEGER NOT NULL CHECK(age >= 0))'
    )
    conn.commit()
    return conn
