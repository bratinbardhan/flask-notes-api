import sqlite3

DB_PATH = "notes.db"


def get_conn(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=DB_PATH):
    sql = (
        "CREATE TABLE IF NOT EXISTS notes ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "title TEXT NOT NULL, "
        "body TEXT NOT NULL, "
        "tag TEXT DEFAULT 'general', "
        "created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
    )
    with get_conn(db_path) as conn:
        conn.execute(sql)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_notes_tag ON notes(tag)")
