class TodoManager:
    def __init__(self):
        # List to store all tasks
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description=""):
        task = {
            "id": self.next_id,
            "title": title,
            "description": description,
            "completed": False
        }
        self.tasks.append(task)
        self.next_id += 1
        return task["id"]

    def get_all_tasks(self):
        return self.tasks

    def get_task_by_id(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def update_task(self, task_id, new_title, new_description):
        task = self.get_task_by_id(task_id)
        if task:
            task["title"] = new_title
            task["description"] = new_description
            return True
        return False

    def delete_task(self, task_id):
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task_complete(self, task_id):
        task = self.get_task_by_id(task_id)
        if task:
            task["completed"] = True
            return True
        return False

    def mark_task_incomplete(self, task_id):
        task = self.get_task_by_id(task_id)
        if task:
            task["completed"] = False
            return True
        return False
