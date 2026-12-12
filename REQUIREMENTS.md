# Timetable Desk requirements and evidence

Source: [ASSESSMENT.txt](ASSESSMENT.txt). Phases 1–5 are complete. See [test cases and browser checks](TEST_PLAN.md) for observed results. Assistant verification uses tests/test_assistant.py in Mock Mode. Backend verification uses tests/test_db.py. Submission screenshots and the [demo](PLAN.md) remain planned.

## Delivery and behavior

| ID | Requirement | Demonstration or acceptance check | Status |
| --- | --- | --- | --- |
| R01 | Intermediate assessment, 150 minutes, seven workflow steps from analysis through Git | PLAN.md phases 1–10 and Git history | Planned |
| R02 | Develop primarily by prompting with an allowed AI assistant. Retain every prompt, including design and revisions | AGENTS.md and chronological PROMPTS.md | Planned |
| R03 | Review, run, test and explain generated work in the viva | REPORT.md review notes, test results and D4, D7, D8 walkthrough of prompts, code, schema and cases | Planned |
| R04 | Python 3.10+, local virtual environment, Streamlit, SQLite | README.md version and launch checks, requirements.txt, app.py, db.py, S1 | Planned |
| R05 | Git and GitHub, all source and required configuration, reproducible evaluator setup | GitHub commit history, README.md clean-clone check, requirements.txt, schema.sql and scripts/seed.py | Planned |
| R06 | Environment-only API configuration. No keys, passwords, .env, virtual environments or caches in Git | .gitignore, README.md variable names, staged-file and tracked-file review | Planned |
| R07 | Use instructor API when available. Keep clearly labelled rule-based fallback demonstrable without it | selector.py, test_assistant.py offline cases, instructor contract unavailable, S1, D5 | Mock Mode verified |
| R08 | Create timetable.db with courses(course_id, course_code, course_name, faculty_name) | schema.sql, test_db.py column and unique-code checks, S2 pending | Backend verified |
| R09 | Create timetable(schedule_id, course_code, day, start_time, end_time, room) linked by course_code | schema.sql, test_db.py foreign key and time checks, S2 pending | Backend verified |
| R10 | Fictional data only, 15 sessions across five courses and five working days, exceeding the minimum of ten across four courses | scripts/seed.py, test_db.py counts, weekday coverage and preservation after reseeding, S2 pending | Backend verified |
| R11 | Feature 1. Add and view timetable records | ui.py, db.py, test_db.py and Phase 5 browser checks in TEST_PLAN.md | Verified |
| R12 | Feature 2. Define Python tools including get_timetable(course_code, day) and list_courses(). Document each purpose and parameter | tools.py docstrings, TOOL_DESIGN.md contracts, test_assistant.py and S3 | Mock Mode verified |
| R13 | Feature 3. Map natural language to a tool and arguments | selector.py, test_assistant.py next Python lecture, DBMS location and Friday classes, D4–D5 | Mock Mode verified |
| R14 | Feature 4. Python alone validates and dispatches. No arbitrary code or model SQL | validation.py, assistant.py, tools.py, test_assistant.py unexpected tool, extra argument and malformed proposal produce no call | Mock Mode verified |
| R15 | Check required arguments, allowed weekdays and known codes. Explain invalid inputs | test_assistant.py missing code, unknown code and Saturday, S5, D6 | Mock Mode verified |
| R16 | Validate additions and handle storage errors gracefully | test_db.py blank room, reversed times, duplicate record and failed write, Add Class manual check | Planned |
| R17 | Feature 5. Ground final text in actual tool output | test_assistant.py valid CS101 Monday lookup matches stored times and room, changed fixture changes answer, S4 | Mock Mode verified |
| R18 | Distinguish no schedule from bad input and lookup failure | test_assistant.py CS101 Friday returns an empty result, simulated database error produces a separate message, D6 | Mock Mode verified |
| R19 | Save and display timestamp, student question, mode, tool name, arguments, result and status | test_assistant.py stored snapshot matches response, UI redraw pending, S6, D7 | Mock Mode verified |
| R20 | Editorial paper and forest identity, responsive layout, accessible controls, visible mode and reduced motion | DESIGN_SYSTEM.md, UI_DESIGN.md, T25, S1, D1–D7 | Planned |
| R21 | Roughly ten-minute silent working-project MP4 and matching timestamped voice-over script | demo/timetable-desk.mp4 and demo/voice-over.md playback and timing check, D1–D8 | Planned |
| R22 | Overview with live date, next class, counts and two actions | ui.py, T23–T25, S1 | Render and counts verified |
| R23 | Assistant examples, loading, feedback and expandable Execution Details | ui.py, T01–T10, T17, S4–S5 | Three browser outcomes verified |
| R24 | Timetable week, weekday and course filters, ordered times, code, course, faculty, room and Next indicator | ui.py, T23, S8 | Filters and Next verified |
| R25 | Add Class, reset, validation, duplicate and conflict checks | T11–T14, T22, S7, D3 | Required field and save verified in browser |
| R26 | History newest first, expandable snapshots, four statuses and empty state | T15, T21, T24, S6 | Three statuses and empty history verified in UI |
| R27 | Four allowlisted tools, course-only lookup, Asia/Kolkata weekly rollover, truthful mode | ARCHITECTURE.md, TOOL_DESIGN.md, T17–T19, offline portion of T20, D4–D5 | Mock Mode verified |

## Documentation and screenshots

| ID | Required evidence | Destination and contents | Status |
| --- | --- | --- | --- |
| A1 | Project report sections 1–4 | REPORT.md problem statement, implemented features, architecture and workflow, database design | Planned |
| A2 | Project report sections 5–7 | REPORT.md captioned screenshots, prompts used with PROMPTS.md reference, tests performed with expected and observed results | Planned |
| A3 | Project report sections 8–9 | REPORT.md limitations and improvements, learning outcomes | Planned |
| A4 | README and dependencies | README.md prerequisites, environment, install, seed, API and mock startup, test commands, examples and evidence links. requirements.txt tested dependencies | Planned |
| S1 | Application running | screenshots/01-overview.png showing Streamlit, visible Mock Mode, next class and weekly counts | Planned |
| S2 | Records stored and loaded | screenshots/02-database.png showing populated SQLite course and timetable rows and counts | Planned |
| S3 | Tool definitions | screenshots/03-tools.png showing readable function signatures and docstrings | Planned |
| S4 | Main feature, sample input, valid call and output | screenshots/04-answer.png showing the Monday question, tool, arguments, returned row and grounded answer | Planned |
| S5 | Invalid arguments rejected | screenshots/05-validation.png showing Saturday input, correction and no execution | Planned |
| S6 | Execution history displayed | screenshots/06-history.png showing expanded name, arguments, status and result | Planned |
| S7 | Successful class insertion | screenshots/07-saved.png showing Add Class confirmation after T14 | Planned |
| S8 | Timetable persistence | screenshots/08-friday.png showing the four Friday rows after reload | Planned |

## Grading map

| Category | Criterion | Marks | Evidence | Status |
| --- | --- | ---: | --- | --- |
| Prompt engineering (25) | Requirement and role definition | 5 | PROMPTS.md Phase 1, R01–R03 | Planned |
| Prompt engineering | System, workflow and schema design | 5 | PROMPTS.md phases 2 and 4, ARCHITECTURE.md | Planned |
| Prompt engineering | Code generation | 10 | PROMPTS.md phases 3–5 and corresponding Git changes | Planned |
| Prompt engineering | Testing and improvement | 5 | PROMPTS.md phase 6, A2 | Planned |
| Database and knowledge design (15) | Database creation | 5 | R08–R10, S2 | Planned |
| Database and knowledge design | Schema and data organisation | 5 | schema.sql, ARCHITECTURE.md, R08–R09 | Planned |
| Database and knowledge design | Storage, retrieval and validation | 5 | R10–R11, R16, D3 | Planned |
| Working application (30) | Main input and request | 10 | R13, S4 | Planned |
| Working application | Core processing and AI | 5 | R07, R13–R14, D4–D5 | Planned |
| Working application | Results and records view | 5 | R11, R17, S1, S4, S8 | Planned |
| Working application | Summary, tool and workflow | 5 | R12, R19, S3, S6 | Planned |
| Working application | Validation, error handling and safety | 5 | R14–R16, R18, S5 | Planned |
| Documentation (20) | Project report | 10 | A1–A3 | Planned |
| Documentation | README and setup | 10 | A4, R04–R05, D8 | Planned |
| Screenshot evidence (10) | Submit all required screenshots | 10 | S1–S8, A2 and GitHub screenshots/ directory | Planned |
| **Total** | **Five categories** | **100** | **Submission review** | Planned |
