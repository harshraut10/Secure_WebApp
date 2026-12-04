import sqlite3
from flask import Flask, request

app = Flask(__name__)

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

@app.route("/")
def home():
    return "<h1>Secure Web Application</h1><a href='/login'>Login</a>"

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

if __name__ == "__main__":
    init_db()
    app.run(debug=True)



#to run   -   python "/home/harsh/Desktop/Secure web app/app.py"
