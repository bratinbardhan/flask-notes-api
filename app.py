from flask import Flask, jsonify
from db import get_conn, init_db

app = Flask(__name__)
init_db()


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/notes")
def list_notes():
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    app.run(debug=True)
