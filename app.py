import os
import random

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")

QUOTES = [
    "Make it work, make it right, make it fast.",
    "Simple is better than complex.",
    "If it hurts, do it more often.",
    "Automate the boring stuff.",
]


@app.route("/")
def quote():
    return jsonify(quote=random.choice(QUOTES), version=VERSION)


@app.route("/healthz")
def health():
    return "ok", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
