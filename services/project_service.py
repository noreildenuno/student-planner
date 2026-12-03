"""SQL-bewerkingen voor projecten."""
from database.database import database_connection
from models.project import Project


def all_projects():
    with database_connection() as db:
        return db.execute("SELECT p.*, s.name AS subject FROM projects p JOIN subjects s ON p.subject_id=s.id ORDER BY p.deadline").fetchall()


def add_project(project):
    with database_connection() as db:
        db.execute(
            "INSERT INTO projects(subject_id,title,description,deadline,status,difficulty) VALUES (?,?,?,?,?,?)",
            (project.subject_id, project.title, project.description,
             project.deadline, project.status, project.difficulty),
        )


def update_project(project):
    with database_connection() as db:
        db.execute(
            "UPDATE projects SET subject_id=?,title=?,description=?,deadline=?,status=?,difficulty=? WHERE id=?",
            (project.subject_id, project.title, project.description,
             project.deadline, project.status, project.difficulty, project.id),
        )


def delete_project(item_id):
    with database_connection() as db:
        db.execute("DELETE FROM projects WHERE id=?", (item_id,))
