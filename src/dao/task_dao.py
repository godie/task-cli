from model.task import Task
import json
import os


class TaskDao: 
    FILE = 'tasks.json' # default
    
    def __init__(self):
        self.tasks = {'tasks': []}
        if not os.path.exists(self.FILE):
            with open(self.FILE, 'w') as file:
                json.dump({'tasks': []}, file)
                #print(f"File '{self.FILE}' created successfully.")
        else:
            with open(self.FILE, 'r') as file:
                raw_json = json.load(file)
                self.tasks['tasks'] = [Task.from_dict(t) for t in raw_json.get('tasks', [])]
                #print(f"File '{self.FILE}' already exists and was loaded.")
    
    def add_task(self, task):
        task.id = self.get_last_id() + 1
        self.tasks['tasks'].append(task)
        self.update_json_file()
    
    def find_task_by_id(self, id):
        for task in self.tasks['tasks']:
            if task.id == id:
                return task
        return None
        
    def get_last_id(self):
        tasks = self.tasks['tasks']
        if not tasks:
            return 0
        return max(t.id if t.id is not None else 0 for t in tasks)
    
    def update_json_file(self):
        with open(self.FILE, 'w') as file:
            json.dump({'tasks': [t.to_dict() for t in self.tasks['tasks']]}, file)

    def get_all_tasks(self):
        return self.tasks['tasks']

