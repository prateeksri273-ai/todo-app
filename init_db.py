import sqlite3

conn = sqlite3.connect("todo.db")

conn.execute("DROP TABLE IF EXISTS tasks")
conn.execute("DROP TABLE IF EXISTS users")

conn.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL
    )
""")

conn.execute("""
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        done INTEGER NOT NULL DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
""")

conn.commit()
conn.close()
print("Database ready")