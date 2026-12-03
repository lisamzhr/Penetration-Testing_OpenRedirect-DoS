from flask import Flask, request, redirect, render_template
from urllib.parse import urlparse

app = Flask(__name__)

USERS = {
    "admin": "password123",
    "user": "user123"
}

def is_safe_url(target):
    if not target:
        return False

    parsed = urlparse(target)

    if parsed.scheme or parsed.netloc:
        return False

    if target.startswith("//"):
        return False

    return target.startswith("/")


def is_same_origin_url(target, request_host):
    if not target:
        return False

    parsed = urlparse(target)
    if not parsed.scheme and not parsed.netloc:
        return False

    return parsed.scheme in ("http", "https") and parsed.netloc == request_host


def is_allowed_redirect(target, request_host):
    return is_safe_url(target) or is_same_origin_url(target, request_host)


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
            if is_allowed_redirect(next_url, request.host):
                return redirect(next_url)
            else:
                return redirect("/dashboard")
        else:
            error = "Username atau password salah."
    next_param = request.args.get("next", "/dashboard")
    return render_template("login.html", error=error, next=next_param)


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)