# Phase 7 — Testing and debugging

Tested 12 December 2026 using the project virtual environment and Brave at 100% zoom. Browser writes used a fresh seeded database. The working database still has 15 timetable records and its existing history entry.

## Automated baseline and final run

` .\.venv\Scripts\python.exe -m unittest discover -s tests` passed 31 tests with zero failures in both runs. Seeding the same temporary database twice produced identical rows: five courses, 15 sessions and three sessions on each Monday through Friday.

## Assessment questions

The offline application displayed Mock Mode. The checks ran through selection, validation, dispatch where applicable, answer formatting and SQLite history. IDs below belong to the temporary assessment run.

| Question | Expected | Observed | Stored history |
| --- | --- | --- | --- |
| When is CS101 on Monday? | Match the SQLite row | Python Programming, Monday 09:00–10:00, B12 | #1, get_timetable, CS101 and Monday, success, exact joined row |
| When is my next lecture? | Request the course | “Which course do you mean? Enter a course code.” | #2, get_next_class, empty arguments, validation_failure, error snapshot |
| Show my classes on Saturday. | Reject before dispatch | “Choose a weekday from Monday to Friday.” The dispatch spy recorded zero calls | #3, get_classes_by_day, Saturday, validation_failure, error snapshot |
| When is CS101 on Friday? | Execute a valid lookup with no rows | “No CS101 classes on Friday.” | #4, get_timetable, CS101 and Friday, empty, zero rows |
| Show my classes on Friday. | Match the three Friday seed rows | CS103 at 09:00 in A21, CS104 at 11:00 in D03 and CS105 at 14:00 in A10 | #5, get_classes_by_day, Friday, success, three joined rows |
| List all available courses. | Match the catalogue | CS101 through CS105, with names and faculty | #6, list_courses, empty arguments, success, five rows |
| When is my next Python lecture? | Roll over after Friday’s last session | At fixed 11 December 2026, 15:01 Asia/Kolkata, returned Monday 14 December 09:00–10:00, B12 | Separate #1, get_next_class, CS101, success, row with occurrence date |

## Browser checks

All five pages opened. Add Class saved CS104 (Computer Networks) on Friday from 15:00 to 15:45 in E07. Friday in Timetable, Friday 18 December in the calendar and the answer to “When is CS104 on Friday?” agreed with SQLite. History showed get_timetable, CS104 and Friday, success and both Friday CS104 sessions. Duplicate and reversed-range submissions showed their specific validation messages. A direct SQLite check confirmed 16 rows and exactly one new session. Overview showed 16 weekly classes and 15h 45m.

The calendar supported keyboard month navigation and rolled from December 2026 into January 2027. February 2028 exposed a 29 February button. Home returned to 12 December in IST and showed the weekend empty state. Escape disengaged the calendar. Page scrolling worked outside it, and Back to next class restored the preview. Inspected the laptop-sized window at 100% zoom. No obvious clipping was observed. An isolated JavaScript fixture also verified leap and non-leap grid lengths and weekday alignment.

## Open checks

Physical touch and trackpad behaviour were outside this run. One automation click on a folded corner during calendar expansion hit a neighbouring date. Keyboard navigation verified the same month transition. The leap-day button was observed in the browser, with date validation covered separately in Python. No application defect requiring a code change was confirmed.

