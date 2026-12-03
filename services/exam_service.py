"""SQL-bewerkingen voor examens."""
from database.database import database_connection
from models.exam import Exam


def all_exams():
    with database_connection() as db:
        return db.execute("SELECT e.*, s.name AS subject FROM exams e JOIN subjects s ON e.subject_id=s.id ORDER BY e.exam_date,e.exam_time").fetchall()


def add_exam(exam):
    with database_connection() as db:
        db.execute(
            "INSERT INTO exams(subject_id,title,exam_date,exam_time,material,studied) VALUES (?,?,?,?,?,?)",
            (exam.subject_id, exam.title, exam.exam_date, exam.exam_time,
             exam.material, int(exam.studied)),
        )


def update_exam(exam):
    with database_connection() as db:
        db.execute(
            "UPDATE exams SET subject_id=?,title=?,exam_date=?,exam_time=?,material=?,studied=? WHERE id=?",
            (exam.subject_id, exam.title, exam.exam_date, exam.exam_time,
             exam.material, int(exam.studied), exam.id),
        )


def delete_exam(item_id):
    with database_connection() as db:
        db.execute("DELETE FROM exams WHERE id=?", (item_id,))
