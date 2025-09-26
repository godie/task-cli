import datetime
from utils.date_time_utils import date_to_string, string_to_date

class Task:
    
    def __init__(self, description, status = 'todo', created_at=None, updated_at=None):
        now = datetime.datetime.now()
        self._description = description
        self._status = status
        self._updated_at = ''
        self._id = None
        self._created_at = created_at or date_to_string(now)
        self._updated_at = updated_at or self._created_at
    
    def touch(self):
        self._updated_at = date_to_string(datetime.datetime.now())
    
    @property
    def id(self):
        return self._id

    @id.setter
    def id(self,value):
        self._id = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self,value):
        self._status = value
    
    @property
    def created_at(self):
        return self._created_at

    @created_at.setter
    def created_at(self,value):
        self._created_at = value
    
    @property
    def updated_at(self):
        return self._updated_at

    @updated_at.setter
    def updated_at(self,value):
        self._updated_at = value
    
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self,value):
        self._description = value
    
    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
    @staticmethod
    def from_dict(data):
        task = Task(
            description=data.get("description", ""),
            status=data.get("status", "todo"),
            created_at=data.get("created_at")
        )
        task.id = data.get("id")
        task.updated_at = data.get("updated_at", "")
        return task
