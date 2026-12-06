# Student Planner

Student Planner is een terminalapplicatie waarmee je schoolvakken, projecten, examens, taken en deadlines beheert. De gegevens staan in een SQLite-database. Je kunt overzichten als CSV-bestanden exporteren; die zijn te openen in Excel.

## Functionaliteiten

- Schoolvakken toevoegen, bekijken, wijzigen en verwijderen.
- Projecten met vak, deadline, status en moeilijkheid beheren en op deadline sorteren.
- Examens met datum, uur, leerstof en studiestatus beheren.
- Taken aan een vak of project koppelen, prioriteit instellen en afronden.
- Dashboard, komende examens, openstaande en achterstallige taken bekijken.
- CSV-export van vakken, projecten, examens, taken en algemeen overzicht.
- Database met voorbeeldgegevens wordt bij de eerste start automatisch aangemaakt.
- Er is ook een voorbeeld-databasebestand aanwezig in `data/example_database.db`.

## Installatie

Vereist Python 3.10 of hoger. Open een terminal in de map `student_planner`.

```bash
python -m venv venv
```

Activeer de omgeving:

```bash
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

Installeer de requirements:

```bash
pip install -r requirements.txt
```

Er zijn geen externe packages nodig. `requirements.txt` blijft leeg, omdat de app alleen Python-standaardbibliotheken gebruikt. Kopieer `settings.example.json` naar `settings.json` en pas eventueel de paden aan. Dit lokale bestand wordt door Git genegeerd. Paden zijn relatief aan deze projectmap.

```bash
# Windows PowerShell
Copy-Item settings.example.json settings.json
# macOS/Linux
cp settings.example.json settings.json
```

Start de applicatie:

```bash
python main.py
```

Zonder `settings.json` gebruikt de app dezelfde standaardinstellingen. De database wordt op de ingestelde `database_path` opgeslagen. Tabellen en voorbeeldgegevens worden automatisch klaargezet bij de eerste start. `data/example_database.db` is bedoeld om de voorbeeldgegevens vooraf te bekijken; de app gebruikt standaard `data/student_planner.db`. Maak je eigen databasebestand niet openbaar als het persoonlijke gegevens bevat.

Je kunt de meegeleverde voorbeelddatabase als startdatabase gebruiken door die vóór de eerste start naar de standaardlocatie te kopiëren:

```bash
# Windows PowerShell
Copy-Item data/example_database.db data/student_planner.db
# macOS/Linux
cp data/example_database.db data/student_planner.db
```

De app gebruikt dan de gekopieerde database. Laat je deze stap weg, dan maakt de app zelf `data/student_planner.db` met voorbeeldgegevens aan. `settings.json` hoort in de hoofdmap van het project; het `database_path`-pad is relatief aan die map.

Het JSON-instellingenbestand is gewone tekst met twee sleutel-waardeparen. `database_path` bepaalt waar SQLite de gegevens bewaart; `export_folder` bepaalt waar CSV-bestanden terechtkomen. Je kunt deze waarden aanpassen zonder Python-code te wijzigen.

## Rapporten exporteren

Kies in het hoofdmenu **7. Rapport exporteren**, selecteer een rapport en geef een bestandsnaam op. CSV-bestanden komen in de ingestelde exportmap (`exports` standaard) en openen in Excel.

## Projectstructuur

```text
student_planner/
├── main.py
├── settings.example.json
├── requirements.txt
├── README.md
├── .gitignore
├── database/       # SQLite-verbinding, tabellen en voorbeeldgegevens
├── models/         # Eenvoudige klassen voor de gegevens
├── services/       # SQL-bewerkingen voor elke categorie
├── reports/        # CSV-export
├── data/           # Wordt automatisch aangemaakt; database staat lokaal
└── exports/        # CSV-rapporten
```

## Git

De repository staat op GitHub: https://github.com/noreildenuno/student-planner

Download het project met:

```bash
git clone https://github.com/noreildenuno/student-planner.git
cd student-planner
```

De ontwikkelstappen zijn in aparte commits bijgehouden. De database met voorbeeldgegevens staat in de repository. Lokale instellingen, exports, de virtuele omgeving en de persoonlijke database worden door `.gitignore` uitgesloten.
