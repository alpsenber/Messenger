import sqlite3
import threading

db_lock = threading.Lock()
DB_NAME = "messenger.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    with db_lock:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sender TEXT NOT NULL,
                receiver TEXT NOT NULL,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        conn.close()

def save_message(sender, receiver, text):
    with db_lock:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO messages (sender, receiver, text)
            VALUES (?, ?, ?)
        """, (sender, receiver, text))

        conn.commit()
        conn.close()

def get_chat_history(user_1, user_2):
    with db_lock:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT sender, receiver, text, created_at
            FROM messages
            WHERE (sender = ? AND receiver = ?)
               OR (sender = ? AND receiver = ?)
            ORDER BY created_at
        """, (user_1, user_2, user_2, user_1))

        rows = cursor.fetchall()
        conn.close()

        return rows
