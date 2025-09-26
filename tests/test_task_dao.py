import unittest
import os
import json
from model.task import Task
from dao.task_dao import TaskDao

class TestTaskDao(unittest.TestCase):

    def setUp(self):
        self.test_file = 'test_tasks.json'
        self.dao = TaskDao()
        self.dao.tasks = {'tasks': []}
        def safe_update_json_file():
            with open(self.test_file, 'w') as f:
                json.dump(self.dao.tasks, f, default=lambda o: o.__dict__)
        self.dao.update_json_file = safe_update_json_file

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_add_task(self):
        task = Task("Escribir pruebas")
        self.dao.add_task(task)
        self.assertEqual(len(self.dao.tasks['tasks']), 1)
        self.assertEqual(self.dao.tasks['tasks'][0].description, "Escribir pruebas")
        self.assertEqual(self.dao.tasks['tasks'][0].id, 1)

    def test_get_last_id(self):
        self.assertEqual(self.dao.get_last_id(), 0)
        self.dao.add_task(Task("Primera"))
        self.assertEqual(self.dao.get_last_id(), 1)
    
    def test_get_last_id_with_existing_ids(self):
        self.dao.tasks['tasks'] = [
            Task.from_dict({"id": 1, "description": "A"}),
            Task.from_dict({"id": 3, "description": "B"}),
            Task.from_dict({"id": 2, "description": "C"})
        ]
        self.assertEqual(self.dao.get_last_id(), 3)
