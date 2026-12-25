import os
import sqlite3
from contextlib import closing

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quotes.db")


def run(sql, params=()):
    """Run one SQL statement and return any rows."""
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:  # commits automatically
            return [dict(row) for row in conn.execute(sql, params).fetchall()]


def init_db():
    # UNIQUE on quote means SQLite itself blocks duplicates
    run("""CREATE TABLE IF NOT EXISTS quotes_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT NOT NULL UNIQUE,
        author TEXT NOT NULL,
        fetched_at DATETIME DEFAULT CURRENT_TIMESTAMP)""")


def save_quote(quote, author):
    run("INSERT OR IGNORE INTO quotes_history (quote, author) VALUES (?, ?)", (quote, author))


def get_history():
    return run("SELECT * FROM quotes_history ORDER BY fetched_at DESC, id DESC LIMIT 10")


def get_saved_quote():
    rows = run("SELECT quote, author FROM quotes_history ORDER BY RANDOM() LIMIT 1")
    return rows[0] if rows else None
