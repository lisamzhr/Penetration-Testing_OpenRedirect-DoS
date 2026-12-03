from flask import Flask, request, redirect, render_template

app = Flask(__name__)

USERS = {
    "admin": "password123",
    "user": "user123"
}


@app.route("/", methods=["GET"])
def index():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        next_url = request.form.get("next") or request.args.get("next") or "/dashboard"

        if username in USERS and USERS[username] == password:
            return redirect(next_url)
        else:
            error = "Username atau password salah."

    next_param = request.args.get("next", "/dashboard")

    return render_template("login.html", error=error, next=next_param)


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)