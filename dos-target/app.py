"""
TARGET LAB — DoS Vulnerable Web App
HANYA untuk pengujian di environment lokal/VM sendiri (tugas Pentest).
JANGAN di-deploy ke jaringan publik.

Fitur: "Report Generator" — menghitung bilangan prima dari 2 sampai n.
Kerentanan: parameter n dikontrol user, TANPA validasi batas atas,
TANPA rate limiting, TANPA timeout. Request dengan n besar (mis. 50000000)
akan membuat 1 worker Flask sibuk lama -> CPU 100% -> request lain
antre/timeout -> Denial of Service.
"""

from flask import Flask, render_template, request
import time

app = Flask(__name__)


def hitung_prima(n: int):
    """Sengaja naif/tidak efisien (trial division) agar efeknya terasa jelas."""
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
def report():
    # VULNERABLE: tidak ada batas maksimum untuk n, tidak ada rate limit,
    # tidak ada timeout/pembatasan ukuran request.
    n = request.args.get("n", default=1000, type=int)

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


if __name__ == "__main__":
    # debug=False agar mendekati kondisi produksi
    app.run(host="0.0.0.0", port=5000, debug=False)