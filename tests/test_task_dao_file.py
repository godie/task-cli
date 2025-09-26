import unittest
import os
import json
from model.task import Task
from dao.task_dao import TaskDao

class TestTaskDaoFilePersistence(unittest.TestCase):

    def setUp(self):
        self.test_file = 'test_tasks.json'
        # Forzar el DAO a usar el archivo de prueba
        TaskDao.FILE = self.test_file
        self.dao = TaskDao()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_file_creation_and_persistence(self):
        # Verifica que el archivo se haya creado
        self.assertTrue(os.path.exists(self.test_file))

        # Agrega una tarea
        task = Task("Tarea persistente")
        self.dao.add_task(task)

        # Vuelve a cargar desde el archivo
        with open(self.test_file, 'r') as file:
            data = json.load(file)

        self.assertEqual(len(data['tasks']), 1)
        print(data['tasks'][0])
        self.assertEqual(data['tasks'][0]['description'], "Tarea persistente")
        self.assertEqual(data['tasks'][0]['id'], 1)
