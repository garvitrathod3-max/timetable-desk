# SQLite design · timetable.db

Implemented in [schema.sql](schema.sql), [db.py](db.py) and [history.py](history.py). A single fictional cohort shares a recurring Monday–Friday schedule. Every course in the catalogue counts as registered. No student accounts, holidays, term dates or parallel elective groups are assumed.

## Phase 3 setup

Run these commands in PowerShell from the project root. Only the Python standard library is needed.

~~~powershell
.\.venv\Scripts\python.exe -m scripts.seed
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

The default database lives beside db.py. For isolated runs pass db_path pointing to a temporary file to seed_database, list_courses, get_timetable, add_class, save_history and get_history. The history caller supplies a safe question, argument dictionary, result list or error dictionary, status and actual mode. Storage adds a UTC timestamp. Pass already redacted text to save_history.

## Schema

All fields are required, with INTEGER PRIMARY KEY values assigned by SQLite. Use NOT NULL for every other field. Store plain text trimmed at the boundary. Reject blank names, codes and rooms.

| Table | Column | SQLite type and rules |
| --- | --- | --- |
| courses | course_id | INTEGER PRIMARY KEY |
| courses | course_code | TEXT UNIQUE, canonical uppercase |
| courses | course_name | TEXT, full display name |
| courses | faculty_name | TEXT, fictional instructor |
| timetable | schedule_id | INTEGER PRIMARY KEY |
| timetable | course_code | TEXT foreign key to courses.course_code, restrict deletes and key changes |
| timetable | day | TEXT, CHECK membership in Monday, Tuesday, Wednesday, Thursday, Friday |
| timetable | start_time | TEXT, 24-hour HH:MM |
| timetable | end_time | TEXT, same format, CHECK end_time > start_time |
| timetable | room | TEXT, trimmed uppercase, length after trim > 0 |
| execution_history | execution_id | INTEGER PRIMARY KEY |
| execution_history | timestamp | TEXT, fixed-width ISO 8601 UTC with microseconds and Z |
| execution_history | user_question | TEXT, original submitted question with secrets redacted, blank allowed for rejected input |
| execution_history | tool_name | TEXT, registered name or unselected |
| execution_history | arguments | TEXT, JSON object with safe submitted or validated fields |
| execution_history | result | TEXT, JSON array of returned records or safe error object |
| execution_history | status | TEXT, CHECK one of success, validation_failure, empty, execution_error |
| execution_history | mode | TEXT, CHECK one of Mock Mode, Model Connected, recording the actual selector |

One course has zero or many sessions. Enforce uniqueness on (course_code, day, start_time, end_time, room). History stands alone because a request may fail before selection or return several courses. Store snapshots independently of later timetable changes. Order by timestamp descending, then execution_id descending. Validate JSON structure in Python and serialize with the standard library.

## Reads and writes

- Open a short-lived connection for each operation, enable foreign keys before transactions and close explicitly. Initialise from schema.sql once during setup. Report missing or unreadable storage separately from empty results.
- Keep SQL fixed in db.py. Bind values using SQLite placeholders, for example the filter fragment `WHERE t.course_code = ? AND t.day = ?` with values CS101 and Monday. Bind all insert fields, including JSON. Never interpolate input into identifiers, ordering or SQL.
- Join timetable to courses by code. Sort with a fixed weekday rank, start time, then schedule_id. Overview reads course count and the joined week in one snapshot. Count rows for the week and today's weekday, and use the shared next-occurrence calculation. On Saturday and Sunday there are no classes today.
- Parse exact five-character times in Python. Add SQLite checks for digit positions, colon, hours 00–23 and minutes 00–59 so lexical comparisons work. Reject overnight and zero-length intervals.
- For Save Class acquire a write transaction with BEGIN IMMEDIATE, recheck the course and exact duplicate, then check same-day overlap using `start_time < ? AND end_time > ?` bound to the proposed end and start. Reject any overlap for this cohort, even across different rooms. Adjacent sessions are valid. Insert and commit once or roll back and show the appropriate correction. The same write rules apply to sample data.
- A separate history transaction records each Assistant submission. Do not log page reads, class saves or expander changes as tool executions. Report a logging failure separately from the lookup result.

## Fictional seed manifest

| Code | Course | Faculty | Recognised short name |
| --- | --- | --- | --- |
| CS101 | Python Programming | Mira Sen | Python |
| CS102 | Database Management Systems | Ravi Das | DBMS |
| CS103 | Data Structures | Leena Roy | DS |
| CS104 | Computer Networks | Noor Ali | CN |
| CS105 | Operating Systems | Dev Shah | OS |

Each cell denotes one session for the indicated day and time. Full course and faculty names come from the join.

| Day | 09:00–10:00 | 11:00–12:00 | 14:00–15:00 |
| --- | --- | --- | --- |
| Monday | CS101 · B12 | CS102 · C04 | CS103 · A21 |
| Tuesday | CS104 · D03 | CS105 · A10 | CS101 · B14 |
| Wednesday | CS102 · C04 | CS103 · A21 | CS104 · D03 |
| Thursday | CS105 · A10 | CS101 · B12 | CS102 · C08 |
| Friday | CS103 · A21 | CS104 · D03 | CS105 · A10 |

scripts/seed.py loads five courses and 15 sessions transactionally. It matches by code and session unique key, skips identical records and aborts on conflicting existing data. Rerunning against an unchanged seed gives five courses, three sessions per weekday and three per course. Later additions and history survive setup.

CS101 on Friday intentionally returns no rows. Ask about DBMS without a day to demonstrate that rooms can differ. For the insertion demo use CS104 on Friday 15:00–16:00 in D03. It touches the previous end time, keeps the empty case intact and increases the weekly count to 16.
