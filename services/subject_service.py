"""SQL-bewerkingen voor schoolvakken."""
from database.database import database_connection


def all_subjects():
    with database_connection() as db:
        return db.execute("SELECT * FROM subjects ORDER BY name").fetchall()


def add_subject(subject):
    with database_connection() as db:
        db.execute(
            "INSERT INTO subjects(name, description) VALUES (?, ?)",
            (subject.name, subject.description),
        )


def update_subject(subject):
    with database_connection() as db:
        db.execute(
            "UPDATE subjects SET name=?, description=? WHERE id=?",
            (subject.name, subject.description, subject.id),
        )


def delete_subject(item_id):
    with database_connection() as db:
        db.execute("DELETE FROM subjects WHERE id=?", (item_id,))
