"""SQL-bewerkingen voor taken en deadlines."""
from database.database import connect


def all_tasks():
    with connect() as db:
        return db.execute("SELECT t.*, s.name AS subject, p.title AS project FROM tasks t LEFT JOIN subjects s ON t.subject_id=s.id LEFT JOIN projects p ON t.project_id=p.id ORDER BY t.deadline").fetchall()


def add_task(values):
    with connect() as db:
        db.execute("INSERT INTO tasks(title,description,deadline,priority,subject_id,project_id) VALUES (?,?,?,?,?,?)", values)


def update_task(item_id, values):
    with connect() as db:
        db.execute("UPDATE tasks SET title=?,description=?,deadline=?,priority=?,subject_id=?,project_id=? WHERE id=?", (*values, item_id))


def delete_task(item_id):
    with connect() as db:
        db.execute("DELETE FROM tasks WHERE id=?", (item_id,))


def set_completed(item_id, completed):
    with connect() as db:
        db.execute("UPDATE tasks SET completed=? WHERE id=?", (int(completed), item_id))
