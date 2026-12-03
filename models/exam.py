"""Een examen met datum, leerstof en studiestatus."""
class Exam:
    def __init__(self, item_id, subject_id, title, exam_date,
                 exam_time="", material="", studied=False):
        self.id = item_id
        self.subject_id = subject_id
        self.title = title
        self.exam_date = exam_date
        self.exam_time = exam_time
        self.material = material
        self.studied = studied
