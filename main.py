"""Student Planner: eenvoudige terminalapp met menu's en SQLite."""
from datetime import date
from database.database import initialize_database, database_connection
from services import subject_service as subject_service
from services import project_service as project_service
from services import exam_service as exam_service
from services import task_service as task_service
from reports.export import export_report
from models.subject import Subject
from models.project import Project
from models.exam import Exam
from models.task import Task


def ask(question):
    while True:
        answer = input(question).strip()
        if answer:
            return answer
        print("Vul een waarde in.")


def ask_date(question):
    while True:
        value = ask(question)
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            print("Gebruik JJJJ-MM-DD, bijvoorbeeld 2026-12-31.")


def ask_number(question):
    while True:
        try:
            return int(ask(question))
        except ValueError:
            print("Geef een getal in.")


def show(rows, columns):
    if not rows:
        print("Geen gegevens gevonden.")
    for row in rows:
        print(" | ".join(label + ": " + str(row[key]) for key, label in columns))


def choose_subject():
    rows = subject_service.all_subjects()
    show(rows, [("id", "ID"), ("name", "Vak")])
    while True:
        value = ask_number("ID van het vak: ")
        if any(row["id"] == value for row in rows):
            return value
        print("Dit vak bestaat niet.")


def dashboard():
    with database_connection() as db:
        active = db.execute("SELECT COUNT(*) FROM projects WHERE status!='Afgewerkt'").fetchone()[0]
        exams = db.execute("SELECT COUNT(*) FROM exams WHERE exam_date>=?", (date.today().isoformat(),)).fetchone()[0]
        open_tasks = db.execute("SELECT COUNT(*) FROM tasks WHERE completed=0").fetchone()[0]
        done = db.execute("SELECT COUNT(*) FROM tasks WHERE completed=1").fetchone()[0]
        print(f"\nActieve projecten: {active} | Komende examens: {exams} | Open taken: {open_tasks} | Afgewerkt: {done}")
        print("Komende examens:")
        show(db.execute("SELECT e.title,s.name AS vak,e.exam_date,e.exam_time FROM exams e JOIN subjects s ON e.subject_id=s.id WHERE e.exam_date>=? ORDER BY e.exam_date LIMIT 5", (date.today().isoformat(),)).fetchall(), [("title", "Examen"), ("vak", "Vak"), ("exam_date", "Datum"), ("exam_time", "Uur")])
        print("Eerstvolgende deadlines:")
        show(db.execute("SELECT title,deadline FROM projects WHERE status!='Afgewerkt' UNION ALL SELECT title,deadline FROM tasks WHERE completed=0 ORDER BY 2 LIMIT 5").fetchall(), [("title", "Item"), ("deadline", "Deadline")])


def subject_menu():
    while True:
        print("\nVAKKEN: 1 bekijken  2 toevoegen  3 aanpassen  4 verwijderen  0 terug")
        choice = input("> ").strip()
        try:
            if choice == "1":
                rows = subject_service.all_subjects()
                show(rows, [("id", "ID"), ("name", "Naam"), ("description", "Beschrijving")])
            elif choice == "2":
                name = ask("Naam: ")
                description = input("Beschrijving: ")
                # Maak een Subject-object en sla de gegevens daarvan op.
                new_subject = Subject(None, name, description)
                subject_service.add_subject(new_subject)
                print("Schoolvak toegevoegd.")
            elif choice == "3":
                rows = subject_service.all_subjects()
                show(rows, [("id", "ID"), ("name", "Naam"), ("description", "Beschrijving")])
                item_id = ask_number("ID van het aan te passen vak: ")
                name = ask("Nieuwe naam: ")
                description = input("Nieuwe beschrijving: ")
                changed_subject = Subject(item_id, name, description)
                subject_service.update_subject(changed_subject)
                print("Schoolvak aangepast.")
            elif choice == "4":
                rows = subject_service.all_subjects()
                show(rows, [("id", "ID"), ("name", "Naam")])
                item_id = ask_number("ID van het te verwijderen vak: ")
                subject_service.delete_subject(item_id)
                print("Schoolvak verwijderd.")
            elif choice == "0":
                return
            else:
                print("Kies 0, 1, 2, 3 of 4.")
        except Exception as error:
            print("Actie mislukt:", error)


def project_menu():
    while True:
        print("\nPROJECTEN: 1 bekijken  2 toevoegen  3 aanpassen  4 verwijderen  0 terug")
        choice = input("> ").strip()
        try:
            if choice == "1": show(project_service.all_projects(), [("id", "ID"), ("title", "Titel"), ("subject", "Vak"), ("deadline", "Deadline"), ("status", "Status"), ("difficulty", "Moeilijkheid")])
            elif choice in ("2", "3"):
                values = (choose_subject(), ask("Titel: "), input("Beschrijving: "), ask_date("Deadline (JJJJ-MM-DD): "), ask_choice("Status: ", ["Niet begonnen", "Bezig", "Afgewerkt"]), ask_choice("Moeilijkheid: ", ["Makkelijk", "Gemiddeld", "Moeilijk"]))
                if choice == "2":
                    project = Project(None, *values)
                    project_service.add_project(project)
                    print("Project toegevoegd.")
                else:
                    item_id = ask_number("Project-ID: ")
                    project = Project(item_id, *values)
                    project_service.update_project(project)
                    print("Project aangepast.")
            elif choice == "4": project_service.delete_project(ask_number("Project-ID: "))
            elif choice == "0": return
            else: print("Ongeldige keuze.")
        except Exception as error: print("Actie mislukt:", error)


def ask_choice(question, choices):
    print("Keuzes:", ", ".join(choices))
    while True:
        answer = ask(question)
        if answer in choices: return answer
        print("Kies een optie uit de lijst.")


def exam_menu():
    while True:
        print("\nEXAMENS: 1 bekijken  2 toevoegen  3 aanpassen  4 verwijderen  0 terug")
        choice = input("> ").strip()
        try:
            if choice == "1": show(exam_service.all_exams(), [("id", "ID"), ("title", "Titel"), ("subject", "Vak"), ("exam_date", "Datum"), ("exam_time", "Uur"), ("studied", "Gestudeerd")])
            elif choice in ("2", "3"):
                studied = ask_choice("Gestudeerd? ja/nee: ", ["ja", "nee"]) == "ja"
                values = (choose_subject(), ask("Titel: "), ask_date("Datum (JJJJ-MM-DD): "), input("Uur (optioneel): "), input("Leerstof: "), int(studied))
                if choice == "2":
                    exam = Exam(None, *values)
                    exam_service.add_exam(exam)
                    print("Examen toegevoegd.")
                else:
                    item_id = ask_number("Examen-ID: ")
                    exam = Exam(item_id, *values)
                    exam_service.update_exam(exam)
                    print("Examen aangepast.")
            elif choice == "4": exam_service.delete_exam(ask_number("Examen-ID: "))
            elif choice == "0": return
            else: print("Ongeldige keuze.")
        except Exception as error: print("Actie mislukt:", error)


def task_menu():
    while True:
        print("\nTAKEN: 1 bekijken  2 toevoegen  3 aanpassen  4 verwijderen  5 afronden  0 terug")
        choice = input("> ").strip()
        try:
            if choice == "1": show(task_service.all_tasks(), [("id", "ID"), ("title", "Titel"), ("deadline", "Deadline"), ("priority", "Prioriteit"), ("completed", "Afgewerkt")])
            elif choice in ("2", "3"):
                values = (ask("Titel: "), input("Beschrijving: "), ask_date("Deadline (JJJJ-MM-DD): "), ask_choice("Prioriteit: ", ["Laag", "Gemiddeld", "Hoog"]), None, None)
                link_type = ask_choice("Koppelen aan vak, project of niets? ", ["vak", "project", "niets"])
                if link_type == "vak": values = (*values[:4], choose_subject(), None)
                elif link_type == "project":
                    available_projects = project_service.all_projects()
                    show(available_projects, [("id", "ID"), ("title", "Project"), ("subject", "Vak")])
                    project_id = ask_number("ID van het project: ")
                    if not any(row["id"] == project_id for row in available_projects):
                        raise ValueError("Dit project bestaat niet.")
                    values = (*values[:4], None, project_id)
                if choice == "2":
                    task = Task(None, values[0], values[1], values[2],
                                values[3], False, values[4], values[5])
                    task_service.add_task(task)
                    print("Taak toegevoegd.")
                else:
                    item_id = ask_number("Taak-ID: ")
                    task = Task(item_id, values[0], values[1], values[2],
                                values[3], False, values[4], values[5])
                    task_service.update_task(task)
                    print("Taak aangepast.")
            elif choice == "4": task_service.delete_task(ask_number("Taak-ID: "))
            elif choice == "5": task_service.set_completed(ask_number("Taak-ID: "), True)
            elif choice == "0": return
            else: print("Ongeldige keuze.")
        except Exception as error: print("Actie mislukt:", error)


def deadlines():
    today = date.today().isoformat()
    with database_connection() as db:
        print("Achterstallige taken:")
        show(db.execute("SELECT title,deadline,priority FROM tasks WHERE completed=0 AND deadline<? ORDER BY deadline", (today,)).fetchall(), [("title", "Taak"), ("deadline", "Deadline"), ("priority", "Prioriteit")])
        print("Komende taken:")
        show(db.execute("SELECT title,deadline,priority FROM tasks WHERE completed=0 AND deadline>=? ORDER BY deadline", (today,)).fetchall(), [("title", "Taak"), ("deadline", "Deadline"), ("priority", "Prioriteit")])
        print("Actieve projecten op deadline:")
        show(db.execute("SELECT title,deadline,status FROM projects WHERE status!='Afgewerkt' ORDER BY deadline").fetchall(), [("title", "Project"), ("deadline", "Deadline"), ("status", "Status")])


def main():
    initialize_database()
    while True:
        print("\n=== STUDENT PLANNER ===\n1 Dashboard\n2 Schoolvakken beheren\n3 Projecten beheren\n4 Examens beheren\n5 Taken beheren\n6 Deadlines bekijken\n7 Rapport exporteren\n0 Afsluiten")
        choice = input("> ").strip()
        try:
            if choice == "1": dashboard()
            elif choice == "2": subject_menu()
            elif choice == "3": project_menu()
            elif choice == "4": exam_menu()
            elif choice == "5": task_menu()
            elif choice == "6": deadlines()
            elif choice == "7":
                report = ask_choice("Welk rapport? ", ["vakken", "projecten", "examens", "openstaande taken", "algemeen overzicht"])
                print("Opgeslagen:", export_report(report, ask("Bestandsnaam: ")))
            elif choice == "0":
                print("Tot ziens!"); break
            else: print("Kies een nummer uit het menu.")
        except (ValueError, OSError) as error: print("Invoer of bestand ongeldig:", error)


if __name__ == "__main__":
    main()
