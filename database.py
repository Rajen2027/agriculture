import sqlite3

DB_NAME = "farmer_ai.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        answer TEXT,
        crop TEXT,
        disease TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_record(question, answer, crop, disease):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chat_history
    (question, answer, crop, disease)
    VALUES (?, ?, ?, ?)
    """, (question, answer, crop, disease))

    conn.commit()
    conn.close()


def load_records():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT question, answer, crop, disease
    FROM chat_history
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data