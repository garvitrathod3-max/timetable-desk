# Verification and demonstration plan

**Phase 5 results** — Streamlit 1.68.0 launched on localhost port 18505. In Brave, an isolated seeded copy returned three DBMS sessions, rejected Saturday and reported no CS101 classes on Friday. History showed the three questions newest first. The expanded successful entry showed the saved arguments and records. An empty form displayed the backend course error. Saving CS104 Friday 15:00–16:00 in D03 produced a fourth Friday row and 16 weekly sessions. The Friday CS101 filter was empty. At 150% and 200% zoom navigation wrapped and the timetable and Overview adapted to the narrower viewport. No physical phone was tested. Streamlit AppTest loaded all five pages, checked all four tool definitions and verified empty History. All 28 backend tests passed. The project database retained 15 sessions and zero executions.

**Phase 4 results** — 28 tests passed in the project .venv, including 14 [assistant tests](tests/test_assistant.py) and the 14 database tests. Run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` after installing requirements.txt. Verified all four questions, clock conversion and rollover, malformed calls, rejection before dispatch, changing room data, history snapshots and separate read and logging failures. The instructor service portion of T20 is conditional and untested. Streamlit checks remain pending.

**Phase 3 results** — All 14 tests in [tests/test_db.py](tests/test_db.py) passed using Python 3.15.2 in .venv and isolated temporary SQLite files. The suite checks schema, constraints, seed rollback and repeatability, lookups, ordering, input validation, conflicts and history persistence. T14 retained the new ID and 16 sessions after setup. The project database stayed at 15 sessions. Assistant and UI scenarios remain planned.

For later phases use the [seed manifest](DATABASE_DESIGN.md) and a controlled Asia/Kolkata clock. Unless specified, start on Monday 7 December 2026 at 08:30 IST in Mock Mode. Restore the fixture between tests. Record actual results, failing steps, corrections and reruns in REPORT.md. Keep each debugging prompt in PROMPTS.md.

## Core scenarios

| ID | Input or action | Expected result |
| --- | --- | --- |
| T01 | When is cs101 on monday? | get_timetable receives CS101 and Monday. One 09:00–10:00 Python row in B12. Changing the fixture room changes the answer |
| T02 | When is my next lecture? | Request the missing course code. No timetable tool executes |
| T03 | When is CS999 on Monday? | Unknown course correction. No tool call |
| T04 | Show my classes on Saturday | Monday–Friday correction. No day lookup |
| T05 | When is CS101 on Friday? | Valid call, empty list, “No CS101 classes on Friday.” and empty status |
| T06 | List all available courses. | list_courses with no arguments returns CS101–CS105 in order |
| T07 | Show my classes on Friday. | get_classes_by_day returns CS103 at 09:00, CS104 at 11:00 and CS105 at 14:00 |
| T08 | When is my next Python lecture? | get_next_class resolves CS101 and returns 7 December at 09:00 in B12 |
| T09 | Submit whitespace | Prompt for a question without contacting the API or running a tool |
| T10 | What is the weather? | Explain supported timetable queries. No tool or invented answer |
| T11 | Enter 11:00–10:00, equal times or 25:00 | Inline time correction and no insert |
| T12 | Add CS101 Monday 09:00–10:00 B12 | Exact duplicate message before overlap check. Still 15 rows |
| T13 | Add CS104 Monday 09:30–10:30 D03 | Conflict names CS101 and its interval. No insert even in a different room |
| T14 | Add CS104 Friday 15:00–16:00 D03, reload | Adjacent session accepted once. Confirmation, 16 weekly sessions and four Friday rows |
| T15 | Submit T01, T04 and T05 then reopen History and expand each | Three persistent entries newest first. Compare question, timestamp, mode, tool, arguments, result and status. No extra call on redraw |

## Boundary and integration checks

| ID | Action | Expected result |
| --- | --- | --- |
| T16 | Initialise twice then reseed after T14 | Required columns and keys exist. Five courses and 15 rows over five days initially. Added row survives. Invalid foreign key fails |
| T17 | Where is the DBMS class? | CS102 Monday and Wednesday C04, Thursday C08. No guessed universal room |
| T18 | Python at Monday 09:00, Thursday 11:01 and Saturday noon | Next starts Tuesday 14:00, then next Monday 09:00 for the latter two. A course with no rows returns empty |
| T19 | Offer unknown tool, injected text, extra key, null day, multiple calls or silently changed explicit day | Validation failure before dispatch. No SQL interpolation, writes to schedules or model-authored answer |
| T20 | Remove configuration, simulate timeout and failed authentication, then supply a successful instructor stub | Mock Mode remains usable during outages. One history entry per question. Model Connected only after confirmation. Test real endpoint separately if available |
| T21 | Force a read failure, a failed save and a failed history insert separately | Read error differs from empty, save rolls back, history warning preserves answer. No internal details exposed |
| T22 | Omit each form field, submit whitespace room, stale course or Sunday, then Clear | Targeted feedback. No writes. Reset removes draft and errors |
| T23 | Open Overview and switch Week to Friday with CS101 filter | Initial counts 3 today, 5 courses and 15 weekly. CS101 next at 09:00. Filter shows empty Friday. Clearing restores three sessions |
| T24 | Empty schedule, no history, then weekend with seed restored | No upcoming preview or false entries on empty data. On weekend zero today and Monday next |
| T25 | Navigate by keyboard, use examples, expand results, zoom 200%, inspect at 320, 768 and 1440px with motion reduced | Visible focus and mode, no clipped text, no compulsory motion, examples fill without dispatch. Compare all five screens to UI_DESIGN.md |
| T26 | Clean clone, local setup, seed, launch offline and inspect tracked files | README works without a key. No private credentials, cache, generated database or virtual environment tracked |

Proposed suites under tests/ group T01–T10 and T17–T20 into test_selector.py, test_validation.py, test_tools.py and test_answers.py. Use test_db.py and test_seed.py for T11–T14, T16 and T22, and test_history.py for T15 and persistence failures. Exercise T21–T26 manually as well. Use unittest discovery and an explicit Streamlit walkthrough. Capture evidence only after verifying actual behaviour.

## Phase 6 verification

All 28 unittest cases passed in the project environment. In Brave, a separate seeded database started with 15 sessions. Verified calendar tilt and return, changing seconds, tile counts and navigation, hover effects, page entrances and the next-class marker. Checked DBMS rooms, Saturday rejection and CS101 Friday with no match, then compared all three History entries. Checked missing-course feedback and saved CS104 on Friday at 15:00–16:00 in D03. Friday showed four rows and the weekly count reached 16.

Inspected layouts in 1366×768, 1920×1080 and 390×844 browser frames and checked 200% zoom. Browser captures were for review during the session. Final evidence files remain planned. Frame rate, reduced-motion OS settings, physical touch devices and live midnight rollover were outside the manual checks.

## Phase 6.5 verification

The 28 existing tests and three calendar tests passed. The new cases cover canonical ISO dates, leap years, weekend and recurring weekday lookups, and fresh totals after 45- and 90-minute writes.

Brave checks covered hover and keyboard expansion, the hint, both folds, wheel directions, December/January rollover, up/down dragging, repeated Right presses, Left, Escape, Home, double-click return, scrolling outside the calendar, clock pause/resume and returning to the next-class preview. Inspected the expanded hero at 390×844, 1366×768 and 1920×1080 in scaled browser frames.

Saturday 12 December 2026 was empty. Monday 14 December matched SQLite in order (B12, C04, A21). The date persisted through clock changes and navigation. On a temporary seeded file, a DBMS query produced three sessions and a successful get_timetable history entry. After saving CS104 Monday 15:00–15:45 D03, Monday showed four rows and the totals reached 16 classes and 15h 45m. A separate AppTest fixture with Monday initially empty confirmed the weekday indicator data changed after the first Monday insert.

An isolated JavaScript fixture exercised February 2028, month alignment, reduced-motion logic and simulated touch, short and cancelled gestures. Physical trackpad inertia, touch targeting, OS-level reduced motion and the alternate document-scrolling ScrollTrigger path still need device or environment checks.

## Evidence capture order

Use [REQUIREMENTS.md](REQUIREMENTS.md) filenames. Capture S1 Overview and S2 populated database before adding any rows. Show all four readable signatures and docstrings in S3, using additional frames if needed. In Assistant capture T01 with Execution Details open for S4 and T04 rejected for S5. Run T05, then capture T15 in S6 with an expanded entry. Capture S7 on Add Class after T14 and S8 on the resulting Friday timetable. Use fictional inputs, crop unrelated windows and check that no secrets are visible.

For the [ten-minute demo](PLAN.md) use a separate fresh sample database. Recheck Friday counts after insertion. Confirm no audio stream in the MP4, time each scene against the final cut and keep the voice-over script separate.
