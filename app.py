from flask import Flask, request

app = Flask(__name__)


def calc_nth_term(n: int) -> int:
    if n < 0:
        raise ValueError("n не може бути від'ємним")
    return 3 + 3 * (n - 1)


@app.route("/")
def index():
    n = int(request.args.get("n", 1)) #cfjj
    result = calc_nth_term(n)
    return f"n={n}, a_n={result}"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)