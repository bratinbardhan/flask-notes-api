import json
import sys
import urllib.request

BASE = "http://127.0.0.1:5000"


def list_all():
    with urllib.request.urlopen(f"{BASE}/notes") as r:
        for n in json.loads(r.read().decode()):
            print(f"[{n['id']}] ({n['tag']}) {n['title']}: {n['body']}")


def add_note(title, body, tag="general"):
    payload = json.dumps({"title": title, "body": body, "tag": tag}).encode()
    req = urllib.request.Request(
        f"{BASE}/notes",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as r:
        print(r.read().decode())


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "add" and len(sys.argv) >= 4:
        tag = sys.argv[4] if len(sys.argv) >= 5 else "general"
        add_note(sys.argv[2], sys.argv[3], tag)
    else:
        list_all()
