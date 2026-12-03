"""Maakt de SQLite-database en tabellen klaar."""
import json
import sqlite3
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def load_settings():
    """Lees het JSON-bestand of geef de standaardinstellingen terug."""
    settings_file = BASE_DIR / "settings.json"
    if settings_file.exists():
        try:
            # JSON is gewone tekst met instellingen. json.load maakt er
            # een Python-dictionary van die we met een sleutel kunnen lezen.
            with open(settings_file, "r", encoding="utf-8") as file:
                settings = json.load(file)
            return settings
        except (json.JSONDecodeError, OSError) as error:
            print(f"Instellingen konden niet gelezen worden: {error}. Standaardwaarden worden gebruikt.")
    # Deze dictionary wordt gebruikt als settings.json ontbreekt of fout is.
    default_settings = {
        "database_path": "data/student_planner.db",
        "export_folder": "exports"
    }
    return default_settings


def database_path():
    settings = load_settings()
    # Haal het databasepad uit de instellingen.
    path = Path(settings.get("database_path", "data/student_planner.db"))
    # Een relatief pad begint in de projectmap; een absoluut pad blijft gelijk.
    if path.is_absolute():
        return path
    return BASE_DIR / path


def connect():
    """Open verbinding en schakel foreign keys aan."""
    path = database_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


@contextmanager
def database_connection():
    """Open een verbinding en sluit die altijd na gebruik."""
    connection = connect()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database():
    """Maak tabellen en voeg alleen bij een lege database voorbeelddata toe."""
    with database_connection() as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT NOT NULL DEFAULT ''
            );
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                deadline TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Niet begonnen',
                difficulty TEXT NOT NULL DEFAULT 'Gemiddeld',
                FOREIGN KEY(subject_id) REFERENCES subjects(id) ON DELETE CASCADE
            );
            CREATE TABLE IF NOT EXISTS exams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                exam_date TEXT NOT NULL,
                exam_time TEXT NOT NULL DEFAULT '',
                material TEXT NOT NULL DEFAULT '',
                studied INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY(subject_id) REFERENCES subjects(id) ON DELETE CASCADE
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                deadline TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Gemiddeld',
                completed INTEGER NOT NULL DEFAULT 0,
                subject_id INTEGER,
                project_id INTEGER,
                FOREIGN KEY(subject_id) REFERENCES subjects(id) ON DELETE SET NULL,
                FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE SET NULL
            );
        """)
        count = db.execute("SELECT COUNT(*) FROM subjects").fetchone()[0]
        if count == 0:
            db.executemany("INSERT INTO subjects(name, description) VALUES (?, ?)", [
                ("Python", "Programmeren en applicaties bouwen"),
                ("Wiskunde", "Functies, statistiek en algebra"),
                ("Nederlands", "Taalvaardigheid en literatuur")])
            subject_ids = {row["name"]: row["id"] for row in db.execute("SELECT id, name FROM subjects")}
            today = date.today()
            db.execute("INSERT INTO projects(subject_id,title,description,deadline,status,difficulty) VALUES (?,?,?,?,?,?)",
                       (subject_ids["Python"], "Student Planner", "Bouw een terminalplanner met SQLite.", (today + timedelta(days=14)).isoformat(), "Bezig", "Gemiddeld"))
            db.execute("INSERT INTO projects(subject_id,title,description,deadline,status,difficulty) VALUES (?,?,?,?,?,?)",
                       (subject_ids["Nederlands"], "Boekbespreking", "Lees een boek en maak een bespreking.", (today + timedelta(days=21)).isoformat(), "Niet begonnen", "Makkelijk"))
            db.execute("INSERT INTO exams(subject_id,title,exam_date,exam_time,material,studied) VALUES (?,?,?,?,?,?)",
                       (subject_ids["Wiskunde"], "Toets algebra", (today + timedelta(days=10)).isoformat(), "09:00", "Hoofdstuk 3 en 4", 0))
            db.execute("INSERT INTO exams(subject_id,title,exam_date,exam_time,material,studied) VALUES (?,?,?,?,?,?)",
                       (subject_ids["Python"], "Praktijkexamen Python", (today + timedelta(days=25)).isoformat(), "13:30", "Lijsten, functies en SQLite", 0))
            project_id = db.execute("SELECT id FROM projects WHERE title='Student Planner'").fetchone()[0]
            db.execute("INSERT INTO tasks(title,description,deadline,priority,subject_id,project_id) VALUES (?,?,?,?,?,?)",
                       ("Databasetabellen maken", "Maak tabellen voor vakken, projecten, examens en taken.", (today + timedelta(days=3)).isoformat(), "Hoog", subject_ids["Python"], project_id))
            db.execute("INSERT INTO tasks(title,description,deadline,priority,subject_id) VALUES (?,?,?,?,?)",
                       ("Algebra oefenen", "Maak oefeningen 1 tot en met 10.", (today + timedelta(days=6)).isoformat(), "Gemiddeld", subject_ids["Wiskunde"]))

