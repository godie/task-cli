# src/service/task_service.py
from dao.task_dao import TaskDao
from model.task import Task

class TaskService:
    def __init__(self):
        self.dao = TaskDao()

    def add_task(self, description):
        if not description or not description.strip():
            raise ValueError("La descripción no puede estar vacía.")
        task = Task(description=description.strip())
        self.dao.add_task(task)       
        return task

    def list_tasks(self):
        return self.dao.get_all_tasks()

    def delete_task(self, task_id):
        tasks = self.dao.get_all_tasks()
        filtered = [t for t in tasks if t.id != task_id]
        self.dao.tasks['tasks'] = filtered
        self.dao.update_json_file()
        return len(tasks) != len(filtered)
