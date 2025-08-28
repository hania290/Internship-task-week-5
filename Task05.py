import sqlite3
from flask import Flask

app = Flask(__name__)

# --- Initialize DB ---
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    # create table if not exists
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# --- Insert 3 sample users ---
def insert_users():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    users = [
        ("Alice", "alice@example.com"),
        ("Bob", "bob@example.com"),
        ("Charlie", "charlie@example.com")
    ]

    # insert only if empty
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.executemany("INSERT INTO users (name, email) VALUES (?, ?)", users)
        conn.commit()

    conn.close()

# --- Flask Route to fetch and show users ---
@app.route("/")
def show_users():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name, email FROM users")
    rows = cur.fetchall()
    conn.close()

    # simple HTML output
    output = "<h2>Users in Database:</h2><ul>"
    for r in rows:
        output += f"<li>{r[1]} ({r[2]})</li>"
    output += "</ul>"
    return output

if __name__ == "__main__":
    init_db()
    insert_users()
    app.run(debug=True)
