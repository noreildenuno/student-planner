"""Een schoolvak met een naam en beschrijving."""
from dataclasses import dataclass


@dataclass
class Subject:
    id: int | None
    name: str
    description: str = ""
