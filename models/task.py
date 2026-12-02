"""Een taak die aan een project of schoolvak kan hangen."""
from dataclasses import dataclass


@dataclass
class Task:
    id: int | None
    title: str
    description: str
    deadline: str
    priority: str = "Gemiddeld"
    completed: bool = False
    subject_id: int | None = None
    project_id: int | None = None
