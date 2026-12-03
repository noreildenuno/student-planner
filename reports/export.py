"""Exporteert rapporten als CSV, dat Excel kan openen."""
import csv
from pathlib import Path
from database.database import BASE_DIR, database_connection, load_settings


def export_report(report, filename):
    options = {
        "vakken": ("SELECT name,description FROM subjects ORDER BY name", ["Naam", "Beschrijving"]),
        "projecten": ("SELECT p.title,s.name,p.description,p.deadline,p.status,p.difficulty FROM projects p JOIN subjects s ON p.subject_id=s.id ORDER BY p.deadline", ["Titel", "Vak", "Beschrijving", "Deadline", "Status", "Moeilijkheid"]),
        "examens": ("SELECT e.title,s.name,e.exam_date,e.exam_time,e.material,e.studied FROM exams e JOIN subjects s ON e.subject_id=s.id ORDER BY e.exam_date", ["Titel", "Vak", "Datum", "Uur", "Leerstof", "Gestudeerd"]),
        "openstaande taken": ("SELECT title,description,deadline,priority FROM tasks WHERE completed=0 ORDER BY deadline", ["Titel", "Beschrijving", "Deadline", "Prioriteit"]),
        "algemeen overzicht": ("SELECT 'Project' AS type,title AS item,deadline,status FROM projects UNION ALL SELECT 'Examen',title,exam_date,CASE WHEN studied=1 THEN 'Gestudeerd' ELSE 'Te studeren' END FROM exams UNION ALL SELECT 'Taak',title,deadline,CASE WHEN completed=1 THEN 'Afgewerkt' ELSE 'Openstaand' END FROM tasks ORDER BY 3", ["Soort", "Naam", "Deadline", "Status"]),
    }
    query, headers = options[report]
    folder = Path(load_settings().get("export_folder", "exports"))
    if not folder.is_absolute():
        folder = BASE_DIR / folder
    folder.mkdir(parents=True, exist_ok=True)
    path = Path(filename)
    if path.suffix.lower() != ".csv":
        path = path.with_suffix(".csv")
    if not path.is_absolute():
        path = folder / path
    with database_connection() as db, path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(headers)
        writer.writerows(db.execute(query).fetchall())
    return path
