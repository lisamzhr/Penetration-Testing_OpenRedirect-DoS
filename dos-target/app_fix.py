"""
TARGET LAB — DoS Vulnerable Web App (VERSI SUDAH DI-REMEDIASI)
HANYA untuk pengujian di environment lokal/VM sendiri (tugas Pentest).

Perbaikan yang diterapkan:
1. MAX_N — batas maksimum nilai n yang boleh diproses (input validation)
2. Rate limiting — membatasi jumlah request per IP per menit (Flask-Limiter)
3. Validasi tipe & nilai — menolak input tidak wajar (negatif, bukan angka, dsb)
"""

from flask import Flask, render_template, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import time

app = Flask(__name__)

# --- Perbaikan 2: Rate Limiting ---
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["30 per minute"],  # batas umum untuk semua endpoint
    storage_uri="memory://",
)

# --- Perbaikan 1: Batas maksimum nilai n ---
MAX_N = 100_000  # di atas ini komputasi dianggap terlalu berat, ditolak


def hitung_prima(n: int):
    primes = []
    for num in range(2, n + 1):
        is_prime = True
        for d in range(2, int(num ** 0.5) + 1):
            if num % d == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/report")
@limiter.limit("5 per minute")  # khusus endpoint berat, limit lebih ketat
def report():
    n_raw = request.args.get("n", default="1000")

    # --- Perbaikan 3: Validasi tipe & nilai ---
    try:
        n = int(n_raw)
    except ValueError:
        return jsonify({"error": "Parameter 'n' harus berupa angka bulat."}), 400

    if n < 2:
        return jsonify({"error": "Parameter 'n' harus >= 2."}), 400

    if n > MAX_N:
        return jsonify({
            "error": f"Parameter 'n' melebihi batas maksimum ({MAX_N}). "
                     f"Permintaan ditolak untuk melindungi ketersediaan layanan."
        }), 400

    start = time.time()
    primes = hitung_prima(n)
    elapsed = time.time() - start

    return render_template(
        "report.html",
        n=n,
        count=len(primes),
        sample=primes[:20],
        elapsed=round(elapsed, 3),
    )


@app.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({
        "error": "Terlalu banyak permintaan. Silakan coba lagi beberapa saat lagi.",
        "detail": str(e.description)
    }), 429


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)