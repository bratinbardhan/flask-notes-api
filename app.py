from flask import Flask, jsonify, request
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


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    body = (data.get("body") or "").strip()
    tag = (data.get("tag") or "general").strip().lower()

    if not title or not body:
        return jsonify({"error": "title and body are required"}), 400

    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO notes (title, body, tag) VALUES (?, ?, ?)",
            (title, body, tag),
        )
        note_id = cur.lastrowid
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    return jsonify(dict(row)), 201


if __name__ == "__main__":
    app.run(debug=True)
