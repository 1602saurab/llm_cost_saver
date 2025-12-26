import sqlite3
from app.config import MAX_TOKENS_PER_USER

conn = sqlite3.connect("database/usage.db", check_same_thread=False)
cursor = conn.cursor()

def check_limit(user):
    cursor.execute(
        "SELECT SUM(tokens) FROM usage WHERE user=?",
        (user,)
    )
    total = cursor.fetchone()[0]
    total = total or 0

    if total > MAX_TOKENS_PER_USER:
        raise Exception("Token limit exceeded for user")
