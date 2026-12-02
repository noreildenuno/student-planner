"""Een examen met datum, leerstof en studiestatus."""
from dataclasses import dataclass


@dataclass
class Exam:
    id: int | None
    subject_id: int
    title: str
    exam_date: str
    exam_time: str = ""
    material: str = ""
    studied: bool = False
