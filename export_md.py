import sys
from db import get_conn, init_db


def export_markdown(tag=None):
    init_db()
    with get_conn() as conn:
        if tag:
            rows = conn.execute("SELECT * FROM notes WHERE tag = ? ORDER BY id", (tag,)).fetchall()
        else:
            rows = conn.execute("SELECT * FROM notes ORDER BY id").fetchall()
    lines = ["# Exported Notes", ""]
    for r in rows:
        lines.append(f"## {r['title']} (`{r['tag']}`)")
        lines.append(r["body"])
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    tag_arg = sys.argv[1] if len(sys.argv) > 1 else None
    print(export_markdown(tag_arg))
