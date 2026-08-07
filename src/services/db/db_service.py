import sqlite3

conn = sqlite3.connect(
    "/home/daredevil/work/projectLugog/db/memory.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats(
    chat_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS messages(
    message_id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT,
    chat_id INTEGER,
    role TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP               
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_summaries(
    chat_id INTEGER PRIMARY KEY,
    summary TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    type TEXT NOT NULL,

    run_at DATETIME NOT NULL,

    status TEXT NOT NULL DEFAULT 'pending',

    payload TEXT NOT NULL
);""")
conn.commit()