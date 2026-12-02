"""SQL-bewerkingen voor examens."""
from database.database import connect


def all_exams():
    with connect() as db:
        return db.execute("SELECT e.*, s.name AS subject FROM exams e JOIN subjects s ON e.subject_id=s.id ORDER BY e.exam_date,e.exam_time").fetchall()


def add_exam(values):
    with connect() as db:
        db.execute("INSERT INTO exams(subject_id,title,exam_date,exam_time,material,studied) VALUES (?,?,?,?,?,?)", values)


def update_exam(item_id, values):
    with connect() as db:
        db.execute("UPDATE exams SET subject_id=?,title=?,exam_date=?,exam_time=?,material=?,studied=? WHERE id=?", (*values, item_id))


def delete_exam(item_id):
    with connect() as db:
        db.execute("DELETE FROM exams WHERE id=?", (item_id,))
