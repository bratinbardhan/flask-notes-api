import os
import tempfile
import unittest
from app import create_app


class NotesApiTest(unittest.TestCase):
    def setUp(self):
        self.fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(self.fd)
        self.client = create_app(self.db_path).test_client()

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_create_and_fetch_note(self):
        resp = self.client.post("/notes", json={"title": "BFS", "body": "Uses queue", "tag": "dsa"})
        self.assertEqual(resp.status_code, 201)
        note_id = resp.get_json()["id"]

        got = self.client.get(f"/notes/{note_id}")
        self.assertEqual(got.status_code, 200)
        self.assertEqual(got.get_json()["title"], "BFS")

    def test_filter_and_delete(self):
        r1 = self.client.post("/notes", json={"title": "Joins", "body": "Inner vs Left", "tag": "dbms"})
        nid = r1.get_json()["id"]
        self.client.post("/notes", json={"title": "DFS", "body": "Recursion stack", "tag": "dsa"})

        filtered = self.client.get("/notes?tag=dbms").get_json()
        self.assertEqual(len(filtered), 1)

        del_resp = self.client.delete(f"/notes/{nid}")
        self.assertEqual(del_resp.status_code, 200)

    def test_validation_error(self):
        resp = self.client.post("/notes", json={"title": "Only title"})
        self.assertEqual(resp.status_code, 400)


if __name__ == "__main__":
    unittest.main()
