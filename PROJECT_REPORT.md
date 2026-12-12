# Timetable Desk assessment report

## Problem Statement

A student needs to find the time and room for a lecture and tell whether an unanswered question means missing information or an empty day. Timetable Desk answers from one cohort’s recurring weekly schedule and keeps a record of how each answer was obtained.

## Features Implemented

| Screen | What the evaluator can do |
| --- | --- |
| Overview | Inspect the next class in IST, select a calendar date and see weekly class counts and teaching hours. |
| Assistant | Ask about a course, weekday, room or upcoming lecture. Expand the tool definitions and execution details. |
| Timetable | Filter by weekday and course and read the time, faculty and room in schedule order. |
| Add Class | Save a recurring session with a registered course, weekday, start and end times and room. Duplicate, overlapping and invalid sessions receive validation feedback. |
| History | Inspect the question, timestamp, mode, arguments, result and status of a saved execution. |

## Application Architecture and Workflow

For the verified question **“When is CS101 on Monday?”**, Streamlit passes the text to `ask`. The selector reads the course catalogue and proposes `get_timetable` with `{"course_code":"CS101","day":"Monday"}`. Python parses the proposal, validates the registered course and weekday, checks the filters against the question and dispatches the registered function. SQLite joins the timetable and course rows using bound filter values. The returned row identifies Python Programming, taught by Mira Sen, on Monday from 09:00 to 10:00 in B12. The formatter uses that row for the answer. History stores the question, validated arguments, returned row and success status. Screenshot 4 shows the response and screenshot 7 shows the same question at 17:48:20 IST. [Assistant orchestration](assistant.py) · [Tool implementations](tools.py) · [Storage](db.py) · [History](history.py)

## Database Design

| Table | Role and integrity |
| --- | --- |
| courses | Integer course_id primary key, unique course_code, course_name and faculty_name. |
| timetable | Integer schedule_id primary key, course_code foreign key, weekday, start_time, end_time and room. Times are stored as HH:MM. Range checks and a composite unique constraint protect writes. |
| execution_history | Integer execution_id primary key, UTC timestamp, user_question, mode, tool_name, JSON arguments and result, and constrained status. Each record preserves the outcome at submission time. |

One course can have multiple weekly sessions. The application enables foreign keys per connection and checks scheduling conflicts within the write transaction. Seeding produces three sessions on each working day. [Schema](schema.sql) · [Reproducible fixture](scripts/seed.py)

## Screenshots

![Overview with Mock Mode](docs/screenshots/01-overview-mock-mode.png)

1. The running Overview identifies the operating mode.

![Populated weekly timetable](docs/screenshots/02-populated-timetable.png)

2. The timetable displays the fictional schedule, including course codes, times and rooms.

![Tool definitions](docs/screenshots/03-tool-definitions.png)

3. The Assistant explains the purpose and parameters of its registered tools.

![Successful Monday lookup with expanded execution details](docs/screenshots/04-assistant-success.png)

4. The Monday CS101 answer can be checked against the arguments and returned record.

![Invalid weekday validation](docs/screenshots/05-invalid-weekday.png)

5. Saturday triggers weekday validation before timetable dispatch.

![Empty Friday CS101 result](docs/screenshots/06-empty-lookup.png)

6. Friday is a valid filter. The lookup completes and finds zero CS101 sessions.

![History of the captured queries](docs/screenshots/07-execution-history.png)

7. History shows the successful Monday lookup, a rejected Saturday request and the Friday lookup with no matches, newest first. The Monday question was submitted twice during capture.

## Prompts Used

The Phase 1 prompt established the student task and assessment evidence. Phase 2 specified the schema and four-tool workflow. Phase 3 requested a repeatable seed and validation on writes. Phase 4 required answers from actual rows. Phase 5 connected those operations to Streamlit. The subsequent calendar and polish prompts refined date selection and navigation. Phase 7 requested a fixed IST clock test and an isolated database for writes. Phase 8 requested this evaluator guide and matching screenshots. The complete wording and revisions are in the [prompt log](PROMPTS.md).

## Testing Performed

On a fresh Windows virtual environment, dependency installation succeeded, two seed runs each reported five courses and 15 sessions, and all 31 tests passed. The clean server returned a healthy response on port 18509. Phase 7 independently checked the four assessment cases, course listing, Friday retrieval and next-class rollover. With the clock fixed at 15:01 IST on Friday 11 December 2026, the next Python lecture was Monday 14 December at 09:00 in B12. Adding a 45-minute CS104 session brought the weekly total to 15h 45m. The calendar, filtered timetable and Assistant agreed on the added session, and rejected duplicate and reversed-time submissions left one copy. [Observed test results](TEST_RESULTS.md) · [Test suite](tests/)

## Limitations and Improvements

Mock Mode recognises supported question patterns and course aliases. A future model selector would need the instructor's endpoint contract and would still pass its proposals through Python validation. Recurring weekday storage cannot represent holidays or single-date cancellations. Physical trackpad and touch behaviour remain to be verified. A keyboard month change was verified after an automated corner click landed on a neighbouring date.

## Learning Outcomes

Answer in your own words before submission.

1. Why does a Saturday request fail validation while CS101 on Friday returns an empty result?
2. How did the fixed Friday clock help you verify weekly rollover?
3. Which prompt or test changed your implementation, and how did you check the result?
