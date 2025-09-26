import unittest
from datetime import datetime
from model.task import Task

class TestTask(unittest.TestCase):

    def test_task_creation_defaults(self):
        task = Task("Comprar leche")
        self.assertEqual(task.description, "Comprar leche")
        self.assertEqual(task.status, "todo")
        self.assertIsNotNone(task.created_at)
        self.assertEqual(task.updated_at, "")
        self.assertIsNone(task.id)

    def test_task_setters(self):
        task = Task("Inicial")
        task.description = "Actualizar perfil"
        task.status = "done"
        task.updated_at = "2025-09-25 23:59:59"
        task.created_at = "2025-09-25 20:00:00"
        task.id = 42

        self.assertEqual(task.description, "Actualizar perfil")
        self.assertEqual(task.status, "done")
        self.assertEqual(task.updated_at, "2025-09-25 23:59:59")
        self.assertEqual(task.created_at, "2025-09-25 20:00:00")
        self.assertEqual(task.id, 42)
