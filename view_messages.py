import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("SELECT * FROM messages")

messages = cursor.fetchall()

print("Saved Messages:")

if messages:
    for msg in messages:
        print(msg)
else:
    print("No messages found!")

conn.close()