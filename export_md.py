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
    content = export_markdown(tag_arg)
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Wrote {sys.argv[2]}")
    else:
        print(content)
