import sqlite3
import os
from flask import Flask, request

app = Flask(__name__)

SAFE_DIR = os.path.abspath("files")

def init_db():
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT,
            role TEXT
        )
    """)
    cur.execute("DELETE FROM users")
    cur.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        [
            ("alice", "alice123", "user"),
            ("admin", "admin123", "admin"),
        ],
    )
    conn.commit()
    conn.close()

def init_files():
    os.makedirs("files", exist_ok=True)
    report_path = os.path.join("files", "report.txt")
    if not os.path.exists(report_path):
        with open(report_path, "w") as f:
            f.write("This is a public report.\n")

@app.route("/")
def home():
    return (
        "<h1>Secure Web Application</h1>"
        "<a href='/login'>Login</a> | <a href='/download?file=report.txt'>Download report</a>"
    )

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = sqlite3.connect("app.db")
        cur = conn.cursor()

        # VULNERABLE: user input concatenated directly into the SQL query
        query = (
            "SELECT username, role FROM users WHERE username = '"
            + username
            + "' AND password = '"
            + password
            + "'"
        )
        row = cur.execute(query).fetchone()
        conn.close()

        if row:
            user, role = row
            return f"<h2>Welcome {user}</h2><p>Role: {role}</p>"

        return "Invalid credentials"

    return """
        <h2>Login</h2>
        <form method="POST">
            <input name="username" placeholder="Username">
            <input name="password" type="password" placeholder="Password">
            <button type="submit">Login</button>
        </form>
    """

@app.route("/download")
def download():
    filename = request.args.get("file", "")

    # VULNERABLE: user input used directly in a file path, no sanitization
    # Allows path traversal, e.g. ?file=../app.py or ?file=../../../../etc/passwd
    with open(f"files/{filename}", "r") as f:
        content = f.read()

    return f"<pre>{content}</pre>"

if __name__ == "__main__":
    init_db()
    init_files()
    app.run(debug=True)


#to run   -   python "/home/harsh/Desktop/Secure web app/app.py"
