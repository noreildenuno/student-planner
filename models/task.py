"""Een taak die aan een project of schoolvak kan hangen."""
class Task:
    def __init__(self, item_id, title, description, deadline,
                 priority="Gemiddeld", completed=False,
                 subject_id=None, project_id=None):
        self.id = item_id
        self.title = title
        self.description = description
        self.deadline = deadline
        self.priority = priority
        self.completed = completed
        self.subject_id = subject_id
        self.project_id = project_id
