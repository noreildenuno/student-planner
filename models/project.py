"""Een project of opdracht."""
class Project:
    def __init__(self, item_id, subject_id, title, description, deadline,
                 status="Niet begonnen", difficulty="Gemiddeld"):
        self.id = item_id
        self.subject_id = subject_id
        self.title = title
        self.description = description
        self.deadline = deadline
        self.status = status
        self.difficulty = difficulty
