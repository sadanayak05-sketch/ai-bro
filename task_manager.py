import json
import os
import datetime

class AutomatedTaskManager:
    def __init__(self, storage_path="stonic_tasks.json"):
        self.storage_path = storage_path
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, "r") as f:
                    self.tasks = json.load(f)
            except Exception:
                pass

    def save_tasks(self):
        try:
            with open(self.storage_path, "w") as f:
                json.dump(self.tasks, f, indent=2)
        except Exception:
            pass

    def add_task(self, title, priority="HIGH"):
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "priority": priority,
            "status": "PENDING",
            "created_at": datetime.datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()
        return task

    def list_tasks(self):
        return self.tasks
