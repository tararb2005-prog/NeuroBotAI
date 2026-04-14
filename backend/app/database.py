import sqlite3

conn = sqlite3.connect("app.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message TEXT,
    response TEXT
)
""")

def create_user(username, password):
    cursor.execute("INSERT INTO users VALUES (NULL, ?, ?)", (username, password))
    conn.commit()

def check_user(username, password):
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    return cursor.fetchone()

def save_chat(message, response):
    cursor.execute("INSERT INTO chats VALUES (NULL, ?, ?)", (message, response))
    conn.commit()

def get_all_chats():
    cursor.execute("SELECT message, response FROM chats")
    return cursor.fetchall()