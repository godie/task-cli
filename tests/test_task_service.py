import unittest
from unittest.mock import MagicMock
from service.task_service import TaskService
from model.task import Task

class TestTaskService(unittest.TestCase):
    def setUp(self):
        self.service = TaskService()
        self.service.dao = MagicMock()

    def test_add_task_valid(self):
        self.service.dao.add_task = MagicMock()
        task = self.service.add_task("Comprar leche")
        self.assertIsInstance(task, Task)
        self.assertEqual(task.description, "Comprar leche")

    def test_add_task_empty_string(self):
        with self.assertRaises(ValueError):
            self.service.add_task("")

    def test_add_task_whitespace_only(self):
        with self.assertRaises(ValueError):
            self.service.add_task("   ")

    def test_add_task_none(self):
        with self.assertRaises(ValueError):
            self.service.add_task(None)

    def test_list_tasks_no_filter(self):
        mock_tasks = [Task("Tarea 1"), Task("Tarea 2")]
        self.service.dao.get_all_tasks.return_value = mock_tasks
        result = self.service.list_tasks()
        self.assertEqual(len(result), 2)

    def test_list_tasks_with_status(self):
        mock_tasks = [
            Task("Tarea 1", status="todo"),
            Task("Tarea 2", status="done"),
        ]
        self.service.dao.get_all_tasks.return_value = mock_tasks
        result = self.service.list_tasks(status="done")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].status, "done")

    def test_update_description_valid(self):
        task = Task("Original")
        self.service.dao.find_task_by_id.return_value = task
        self.service.dao.update_json_file = MagicMock()
        updated = self.service.update_description(task.id, "Nueva descripción")
        self.assertEqual(updated.description, "Nueva descripción")

    def test_update_description_none(self):
        self.service.dao.find_task_by_id.return_value = None
        with self.assertRaises(ValueError):
            self.service.update_description(999, "Nueva")

    def test_update_status_valid(self):
        task = Task("Estado")
        self.service.dao.find_task_by_id.return_value = task
        self.service.dao.update_json_file = MagicMock()
        updated = self.service.update_status(task.id, "done")
        self.assertEqual(updated.status, "done")

    def test_update_status_none(self):
        self.service.dao.find_task_by_id.return_value = None
        with self.assertRaises(ValueError):
            self.service.update_status(999, "done")

    def test_delete_task_found(self):
        task1 = Task("A")
        task2 = Task("B")
        self.service.dao.get_all_tasks.return_value = [task1, task2]
        self.service.dao.update_json_file = MagicMock()
        result = self.service.delete_task(task1.id)
        self.assertTrue(result)

    def test_delete_task_not_found(self):
        task1 = Task("A")
        self.service.dao.get_all_tasks.return_value = [task1]
        self.service.dao.update_json_file = MagicMock()
        result = self.service.delete_task(999)
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()
