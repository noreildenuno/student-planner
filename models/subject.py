"""Een schoolvak met een naam en beschrijving."""
class Subject:
    def __init__(self, item_id, name, description=""):
        self.id = item_id
        self.name = name
        self.description = description
