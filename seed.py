from db import get_conn, init_db

SAMPLES = [
    ("Dijkstra Complexity", "O((V + E) log V) with a binary heap.", "dsa"),
    ("ACID Properties", "Atomicity, Consistency, Isolation, Durability.", "dbms"),
    ("HTTP Status Codes", "200 OK, 201 Created, 400 Bad Request, 404 Not Found.", "web"),
]


def main():
    init_db()
    with get_conn() as conn:
        conn.executemany(
            "INSERT INTO notes (title, body, tag) VALUES (?, ?, ?)", SAMPLES
        )
    print(f"Inserted {len(SAMPLES)} sample notes.")


if __name__ == "__main__":
    main()
