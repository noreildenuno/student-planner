"""Een project of opdracht."""
from dataclasses import dataclass


@dataclass
class Project:
    id: int | None
    subject_id: int
    title: str
    description: str
    deadline: str
    status: str = "Niet begonnen"
    difficulty: str = "Gemiddeld"
