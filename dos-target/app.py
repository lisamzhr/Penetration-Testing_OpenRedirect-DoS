from flask import Flask, render_template, request
import time

app = Flask(__name__)

def hitung_prima(n: int):
    """menghitung bilangan prima dengan metode trial division."""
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
    # tidak ada batas input maupun rate limiting
    n = request.args.get("n", default=1000, type=int)

    # menghitung bilangan prima dan waktu eksekusi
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
    app.run(host="0.0.0.0", port=5000, debug=False)