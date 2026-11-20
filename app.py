from flask import Flask, jsonify, request
from db import get_conn, init_db

app = Flask(__name__)
init_db()


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/notes")
def list_notes():
    tag = request.args.get("tag")
    with get_conn() as conn:
        if tag:
            rows = conn.execute(
                "SELECT * FROM notes WHERE tag = ? ORDER BY id DESC", (tag.lower(),)
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


@app.get("/notes/<int:note_id>")
def get_note(note_id):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    if not row:
        return jsonify({"error": "not found"}), 404
    return jsonify(dict(row))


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
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (cur.lastrowid,)).fetchone()
    return jsonify(dict(row)), 201


@app.delete("/notes/<int:note_id>")
def delete_note(note_id):
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    if cur.rowcount == 0:
        return jsonify({"error": "not found"}), 404
    return jsonify({"deleted": note_id})


if __name__ == "__main__":
    app.run(debug=True)
