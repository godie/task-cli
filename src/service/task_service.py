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

    def list_tasks(self, status = None):
        tasks = self.dao.get_all_tasks()
        if status:
            tasks = [t for t in tasks if t.status == status]
        return tasks
    
    def update_description(self, task_id, new_description):
        task = self.dao.find_task_by_id(task_id)
        if not task:
            raise ValueError("Task not found")
        
        task.description = new_description.strip()
        task.touch()
        self.dao.update_json_file()
        return task
    
    def update_status(self, task_id, new_status):
        task = self.dao.find_task_by_id(task_id)
        if not task:
            raise ValueError("Task not found")
        
        task.status = new_status.strip()
        task.touch()
        self.dao.update_json_file()
        return task

    def delete_task(self, task_id):
        tasks = self.dao.get_all_tasks()
        filtered = [t for t in tasks if t.id != task_id]
        self.dao.tasks['tasks'] = filtered
        self.dao.update_json_file()
        return len(tasks) != len(filtered)
