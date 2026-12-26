"""Exercise the API in a disposable directory with a new SQLite database."""

import tempfile
import unittest
from contextlib import chdir

from fastapi.testclient import TestClient


class TaskApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = cls.enterClassContext(tempfile.TemporaryDirectory())
        cls.enterClassContext(chdir(directory))
        from main import app
        from database import engine

        cls.addClassCleanup(engine.dispose)
        cls.client = cls.enterClassContext(TestClient(app))

    def register(self, name):
        account = dict(username=name, email=f"{name}@example.org",
                       first_name=name, last_name="Demo", password="test-only-123")
        self.assertEqual(self.client.post("/auth/", json=account).status_code, 201)
        response = self.client.post("/auth/token", data={
            "username": name, "password": account["password"]
        })
        self.assertEqual(response.status_code, 200)
        return {"Authorization": "Bearer " + response.json()["access_token"]}

    def test_account_permissions(self):
        self.assertEqual(self.client.get("/").status_code, 401)
        account = dict(username="alex", email="alex@example.org", first_name="Alex",
                       last_name="Demo", password="test-only-123")
        self.assertEqual(self.client.post("/auth/", json={**account, "role": "admin"}).status_code, 422)
        headers = self.register("alex")
        self.assertEqual(self.client.post("/auth/", json=account).status_code, 409)
        profile = self.client.get("/user/", headers=headers).json()
        self.assertEqual(profile["role"], "user")
        self.assertNotIn("hashed_password", profile)
        self.assertEqual(self.client.get("/admin/todo", headers=headers).status_code, 403)

    def test_task_ownership(self):
        owner = self.register("river")
        other = self.register("sam")
        task = dict(title="Check docs", description="Review examples", priority=3, complete=False)
        invalid = self.client.post("/todo", headers=owner, json={**task, "priority": 6})
        self.assertEqual(invalid.status_code, 422)
        self.assertEqual(self.client.post("/todo", headers=owner, json=task).status_code, 201)
        created, = self.client.get("/", headers=owner).json()
        path = f"/todo/{created['id']}"
        self.assertEqual(self.client.get("/", headers=other).json(), [])
        self.assertEqual(self.client.get(path, headers=other).status_code, 404)
        self.assertEqual(self.client.put(path, headers=other, json=task).status_code, 404)
        self.assertEqual(self.client.delete(path, headers=other).status_code, 404)
        task["complete"] = True
        self.assertEqual(self.client.put(path, headers=owner, json=task).status_code, 204)
        self.assertTrue(self.client.get(path, headers=owner).json()["complete"])
        self.assertEqual(self.client.delete(path, headers=owner).status_code, 204)
        self.assertEqual(self.client.get("/", headers=owner).json(), [])


if __name__ == "__main__":
    unittest.main()
