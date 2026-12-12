# Timetable Desk

A Streamlit assistant for a university cohort's recurring weekly timetable. Use the calendar to inspect a date, filter the weekly schedule, add a session or ask a question. Execution History shows the tool and database result behind each answer.

## Run on Windows

Open PowerShell in the project folder. Use 64-bit Python 3.11 or later for the pinned Streamlit release. The clean setup was tested with Python 3.15.2. If Python is on PATH, create the environment with:

```powershell
python -m venv .venv
```

For the per-user Python 3.15 installation used in verification, the equivalent command is:

```powershell
& "$env:LOCALAPPDATA\Python\pythoncore-3.15-64\python.exe" -m venv .venv
```

Install the dependencies, create the fictional week and start the server:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m scripts.seed
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 18509 --server.headless true
```

Open [Timetable Desk locally](http://127.0.0.1:18509). Stop the server with Ctrl+C. If that port is in use, choose another free port and open the matching URL. The first installation needs package access. After installation, the labelled **Mock Mode** runs locally without credentials. This version implements the rule-based selector only.

Seeding creates `timetable.db` beside `db.py`. A fresh database has five fictional courses and 15 sessions across Monday to Friday. Repeating the seed command preserves existing classes and history.

## Evaluate the assistant

| Enter in Assistant | Expected on the seeded timetable |
| --- | --- |
| When is CS101 on Monday? | Python Programming, 09:00–10:00 in B12 |
| Show my classes on Saturday. | Requests a weekday from Monday to Friday |
| When is CS101 on Friday? | No CS101 classes on Friday |

Expand **Execution Details** after each question. Open **History** to inspect the stored call. Next-class queries use the current time in Asia/Kolkata and roll forward into the following week when necessary.

## Run the tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

The clean Windows run passed all 31 tests. The report includes screenshots and a worked request. [Project report](PROJECT_REPORT.md) · [Phase 7 browser and automated results](TEST_RESULTS.md) · [Development prompts](PROMPTS.md)

## Submission files

[Official report (PDF)](submission/Timetable_Desk_Project_Report.pdf) | [Editable report](submission/Timetable_Desk_Project_Report.docx) | [Presentation (PDF)](submission/Timetable_Desk_Presentation.pdf) | [Editable slides](submission/Timetable_Desk_Presentation.pptx) | [PowerPoint template](submission/Timetable_Desk_Template.potx) | [Screenshot evidence](docs/screenshots/)
