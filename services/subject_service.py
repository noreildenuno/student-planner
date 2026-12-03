"""SQL-bewerkingen voor schoolvakken."""
from database.database import database_connection


def all_subjects():
    with database_connection() as db:
        return db.execute("SELECT * FROM subjects ORDER BY name").fetchall()


def add_subject(name, description):
    with database_connection() as db:
        db.execute("INSERT INTO subjects(name, description) VALUES (?, ?)", (name, description))


def update_subject(item_id, name, description):
    with database_connection() as db:
        db.execute("UPDATE subjects SET name=?, description=? WHERE id=?", (name, description, item_id))


def delete_subject(item_id):
    with database_connection() as db:
        db.execute("DELETE FROM subjects WHERE id=?", (item_id,))
