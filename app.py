from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")


# Create database and table
def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page and contact form
@app.route("/", methods=["GET", "POST"])
def home():

    success = ""

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if name and email and message:

            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            cursor.execute(
                """INSERT INTO messages (name, email, message)
                   VALUES (?, ?, ?)""",
                (name, email, message)
            )

            conn.commit()
            conn.close()

            success = "Your message has been saved successfully!"

        else:
            success = "Please fill in all fields."

    return render_template("index.html", success=success)


# Run application
if __name__ == "__main__":
    create_database()
    app.run(debug=True)
