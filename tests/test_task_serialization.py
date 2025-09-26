import unittest
from model.task import Task

class TestTaskSerialization(unittest.TestCase):

    def test_to_dict(self):
        task = Task("Serializar")
        task.id = 99
        task.updated_at = "2025-09-26 00:12:00"
        d = task.to_dict()

        self.assertEqual(d["id"], 99)
        self.assertEqual(d["description"], "Serializar")
        self.assertEqual(d["status"], "todo")
        self.assertEqual(d["updated_at"], "2025-09-26 00:12:00")
        self.assertIn("created_at", d)

    def test_from_dict(self):
        data = {
            "id": 42,
            "description": "Deserializar",
            "status": "done",
            "created_at": "2025-09-25 23:00:00",
            "updated_at": "2025-09-26 00:00:00"
        }
        task = Task.from_dict(data)

        self.assertEqual(task.id, 42)
        self.assertEqual(task.description, "Deserializar")
        self.assertEqual(task.status, "done")
        self.assertEqual(task.created_at, "2025-09-25 23:00:00")
        self.assertEqual(task.updated_at, "2025-09-26 00:00:00")
