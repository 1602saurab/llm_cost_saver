import sqlite3
from app.config import COST_PER_1K_TOKENS

conn = sqlite3.connect("database/usage.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usage (
    user TEXT,
    tokens INTEGER,
    cost REAL
)
""")
conn.commit()

def log_usage(user, tokens):
    cost = (tokens / 1000) * COST_PER_1K_TOKENS
    cursor.execute(
        "INSERT INTO usage VALUES (?, ?, ?)",
        (user, tokens, cost)
    )
    conn.commit()
    return cost
