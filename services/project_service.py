"""SQL-bewerkingen voor projecten."""
from database.database import database_connection


def all_projects():
    with database_connection() as db:
        return db.execute("SELECT p.*, s.name AS subject FROM projects p JOIN subjects s ON p.subject_id=s.id ORDER BY p.deadline").fetchall()


def add_project(values):
    with database_connection() as db:
        db.execute("INSERT INTO projects(subject_id,title,description,deadline,status,difficulty) VALUES (?,?,?,?,?,?)", values)


def update_project(item_id, values):
    with database_connection() as db:
        db.execute("UPDATE projects SET subject_id=?,title=?,description=?,deadline=?,status=?,difficulty=? WHERE id=?", (*values, item_id))


def delete_project(item_id):
    with database_connection() as db:
        db.execute("DELETE FROM projects WHERE id=?", (item_id,))
