# Timetable Desk architecture

Phase 2 design only. One Streamlit process serves a local fictional cohort. The SQLite file is the source of truth for the timetable and history. Session state handles transient presentation.

## Proposed project structure

~~~text
timetable-desk/
  app.py                     Streamlit entry, route registration and shared header
  ui.py                      five render functions and reusable rows, forms and details
  config.py                  database path, timezone and environment configuration
  db.py                      connections, schema setup, bound reads and transactional saves
  schema.sql                 table definitions and constraints
  scripts/seed.py            deterministic fictional catalogue and weekly sessions
  selector.py                local intent rules and instructor endpoint adapter
  validation.py              input, proposal and class checks
  tools.py                   four read functions and shared occurrence calculation
  assistant.py               registry, execution coordinator and answer formatter
  history.py                 serialize, append and retrieve execution snapshots
  .streamlit/config.toml     light theme defaults
  assets/
    style.css                scoped visual rules and reduced motion
    calendar.svg             static local illustration
    fonts/                   licensed files and notices when available
  tests/                     isolated unit and integration cases
  requirements.txt           tested dependencies
  README.md, REPORT.md       evaluator setup and project report
  screenshots/, demo/        captured evidence
  timetable.db               generated locally and ignored
~~~

Keep the assessment, prompt log, planning documents and .gitignore at the root. Use small functions in these modules. The UI imports services, services call storage, and storage has no Streamlit dependency. Keep selection and formatting independently testable. Avoid a second server, ORM, background worker or custom frontend build.

## Four paths through the system

1. **Setup** — from the project root the future seed module runs schema setup then loads the [sample week](DATABASE_DESIGN.md). Ordinary page reruns never seed or reset data.
2. **Overview and Timetable** — read joined sessions and the catalogue, capture local time once and compute the next occurrence. Filters affect display only. Requery on navigation or explicit refresh. Display an “as of” time so an idle tab does not imply a live clock.
3. **Assistant and History** — the question “When is CS101 on Monday?” becomes a get_timetable proposal. Python validates CS101 and Monday, checks the registry, invokes the tool, reads the joined B12 row and formats the 09:00–10:00 answer. Persist one snapshot before displaying it. History reads saved snapshots independently. [Tool contracts](TOOL_DESIGN.md) specify rejected and empty paths.
4. **Add Class** — collect fields in a form, check required values, parse times, validate membership and repeat conflict checks inside the write transaction. Commit before confirmation. Read fresh rows after save. Only this form and explicit seeding may change schedules.

## Connection state and safety

Read INSTRUCTOR_API_URL and INSTRUCTOR_API_KEY from the environment, plus a model identifier if the instructor requires it. Never print keys or include them in session state, prompts, history or Git. Keep the endpoint fixed by configuration. Use a bounded request timeout and no background polling.

- With no usable configuration choose **Mock Mode** immediately. With configuration, use a documented authenticated readiness check when available. Otherwise keep the local selector active until a real instructor request establishes connectivity. Attempt that request on the first submission. Use a short “Checking connection…” notice while pending.
- Show **Model Connected** only after a successful authenticated response. Refresh the shared header on that run. Remember the last check time and recheck stale status before claiming a connection. If no readiness check exists, return to Mock Mode on expiry until the next successful request.
- On connection, authentication or timeout failure switch to **Mock Mode**, explain the fallback and run the local selector once for the same question. Allow retry on a later submission. An authenticated but invalid tool proposal is rejected by Python. Never fall back to executing malformed content. Record the mode that actually supplied the proposal.
- The endpoint protocol is unknown until supplied. Keep all provider-specific parsing in selector.py. Offline evaluation requires no network, secret or remote asset.

## Streamlit feasibility and compromises

| Need | Planned approach | Practical limit or fallback |
| --- | --- | --- |
| Five routes and common masthead | Register st.Page functions via [st.navigation](https://docs.streamlit.io/develop/api-reference/navigation/st.navigation) with hidden default menu. Place native st.page_link controls in a horizontal wrapping container beside the wordmark | If alignment varies, use native top navigation and place the wordmark and mode on the line below. Keep native selection and focus cues |
| Editorial styling | Use theme values for native controls. Load local CSS and trusted decorative markup through [st.html](https://docs.streamlit.io/develop/api-reference/text/st.html) with JavaScript disabled | Scope styles to owned classes. Avoid generated class names, test IDs and DOM position. Use native typography where exact control styling is unavailable |
| Hero and rows | Local artwork and a CSS grid in owned presentation markup, native actions beneath. Escape dynamic text and render questions as plain text | A stacked heading and static image are the baseline if overlap, zoom or fonts fail |
| Reliable interaction | [Forms](https://docs.streamlit.io/develop/concepts/architecture/forms) group Ask and Save events. Use native select, time, text, button, status and expander controls | Validation happens on submit. Reserve message slots beside fields. Clear with a separate reset callback before widgets are rebuilt |
| Session lifetime | Keep filters, draft values, current route marker, last response and connection metadata in session state. Use separate persistent keys for drafts that must survive page changes | Browser reload can discard state. Persist only schedules and history in SQLite. Never run a query from a stored question on redraw |
| Motion | Gate optional entrance effects on route change and result effects on new execution ID | Reruns rebuild UI. Drop effects that replay. No animation is required for access to content |

## Phase 6.5 calendar

The Overview component renders the month locally. Session storage keeps the visible month and clock preference under a per-session key. Streamlit session state holds the validated selection across navigation. Only a date selection or clock boundary needs a calendar event in Python. The clock button pauses the display while the boundary check continues.

For example, selecting 2026-12-14 sends that ISO string through the selection trigger. Python checks canonical form, derives Monday and calls db.get_timetable with a bound weekday. The joined results use the same renderer as Timetable. Weekend selection returns an empty list. The database continues to store weekdays. Overview reads the current rows on each rerun to compute dots, counts and total lecture minutes.

The local GSAP 3.13.0 distributions in assets/gsap come from the integrity-checked gsap npm package. Keep their copyright and license headers. Core drives the page timeline and Observer listens on the engaged stage. ScrollTrigger handles document scrolling where available. Streamlit normally scrolls a nested pane, so IntersectionObserver detects tile visibility without querying Streamlit internals. No npm install or network access is needed at runtime.

## Verification boundary

The project requires Python 3.10+ and a local .venv. The current environment reports 3.15.2, within the [Streamlit installation guide’s supported range](https://docs.streamlit.io/get-started/installation/command-line). Check actual package installation and pin a tested release in Phase 3. Use standard-library sqlite3, json and zoneinfo with tzdata for systems without an IANA timezone database. Verify the instructor protocol only if available. This is a design feasibility review. No Streamlit render, database run or live API test has taken place.
