from flask import Flask, jsonify, request
from db import DB_PATH, get_conn, init_db


def create_app(db_path=DB_PATH):
    app = Flask(__name__)
    init_db(db_path)

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/tags")
    def list_tags():
        with get_conn(db_path) as conn:
            rows = conn.execute(
                "SELECT tag, COUNT(*) AS count FROM notes GROUP BY tag ORDER BY count DESC"
            ).fetchall()
        return jsonify([dict(r) for r in rows])

    @app.get("/notes")
    def list_notes():
        tag = request.args.get("tag")
        q = request.args.get("q")
        query = "SELECT * FROM notes WHERE 1=1"
        params = []
        if tag:
            query += " AND tag = ?"
            params.append(tag.lower())
        if q:
            query += " AND (title LIKE ? OR body LIKE ?)"
            like = f"%{q}%"
            params.extend([like, like])
        query += " ORDER BY id DESC"

        with get_conn(db_path) as conn:
            rows = conn.execute(query, params).fetchall()
        return jsonify([dict(r) for r in rows])

    @app.get("/notes/<int:note_id>")
    def get_note(note_id):
        with get_conn(db_path) as conn:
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

        with get_conn(db_path) as conn:
            cur = conn.execute(
                "INSERT INTO notes (title, body, tag) VALUES (?, ?, ?)",
                (title, body, tag),
            )
            row = conn.execute("SELECT * FROM notes WHERE id = ?", (cur.lastrowid,)).fetchone()
        return jsonify(dict(row)), 201

    @app.patch("/notes/<int:note_id>")
    def update_note(note_id):
        data = request.get_json(silent=True) or {}
        with get_conn(db_path) as conn:
            row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
            if not row:
                return jsonify({"error": "not found"}), 404
            title = (data.get("title") or row["title"]).strip()
            body = (data.get("body") or row["body"]).strip()
            tag = (data.get("tag") or row["tag"]).strip().lower()
            conn.execute(
                "UPDATE notes SET title = ?, body = ?, tag = ? WHERE id = ?",
                (title, body, tag, note_id),
            )
            updated = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return jsonify(dict(updated))

    @app.delete("/notes/<int:note_id>")
    def delete_note(note_id):
        with get_conn(db_path) as conn:
            cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        if cur.rowcount == 0:
            return jsonify({"error": "not found"}), 404
        return jsonify({"deleted": note_id})

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
