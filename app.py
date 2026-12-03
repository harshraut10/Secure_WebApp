
from flask import Flask, request, render_template_string

app = Flask(__name__)

users = {
    "admin": "admin123"
}

@app.route("/")
def home():
    return "<h1>Secure Web Application</h1><a href='/login'>Login</a>"

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if users.get(username) == password:
            return f"Welcome {username}"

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
    app.run(debug=True)
