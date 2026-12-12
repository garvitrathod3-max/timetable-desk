"""Native Streamlit controls and escaped presentation for five screens."""

import inspect
import secrets
import sqlite3
from datetime import date, datetime, timedelta
from html import escape

import streamlit as st

import assistant
import db
import history
import selector
import tools


def component(name, html):
    """Bundle the local plugin with each shadow-root component."""
    assets = db.ROOT / "assets"
    # Load local UMD distributions through their CommonJS branch. No CDN or build step.
    plugin = "Observer" if name == "hero" else "ScrollTrigger"
    libraries = [assets / "gsap" / f"{lib}.min.js" for lib in ("gsap", plugin)]
    source = "\n".join(lib.read_text(encoding="utf-8") for lib in libraries if lib.exists())
    bundle = "const vendor = {};\n(function(exports, module){\n" + source + "\n})(vendor, {});\n"
    return st.components.v2.component(
        "desk_" + name, html=html,
        js=bundle + (assets / f"{name}.js").read_text(encoding="utf-8"),
        css=(assets / f"{name}.css").read_text(encoding="utf-8"),
    )


hero = component("hero", (db.ROOT / "assets/hero.html").read_text(encoding="utf-8"))
tiles = component("tiles", '<div class="tiles"></div>')

EXAMPLES = ("When is my next Python lecture?", "Where is the DBMS class?",
            "Show my classes on Friday.", "List all available courses.")
STATUS = {"success": "Success", "empty": "No matches",
          "validation_failure": "Not executed", "execution_error": "Execution error"}


def navigate(page, day="Week"):
    st.session_state.page = page
    if page == "Timetable":
        st.session_state.weekday = day
        st.session_state.subject = "All courses"


def header(screens, page):
    with st.container(horizontal=True, vertical_alignment="center",
                      horizontal_alignment="distribute", key="mast"):
        st.html('<div class="brand">Timetable <i>Desk</i>'
                '<small>Course Timetable Assistant</small></div>', width="content")
        with st.container(horizontal=True, width="content", key="navigation"):
            for title in screens:
                key = "active" if title == page else "nav_" + title.replace(" ", "_")
                st.button(title, key=key, type="tertiary", on_click=navigate, args=(title,))
        st.html(f'<span class="mode">{escape(selector.MODE)}</span>', width="content")


def title(text):
    st.html(f'<h1 class="title">{text}</h1>')


def open_tile():
    day = st.session_state.summary_tiles.view
    if day in ("Week", *db.WEEKDAYS):
        navigate("Timetable", day)


def weekly_minutes(rows):
    """Sum whole minutes before formatting hours, even for split periods."""
    def minutes(value):
        hours, remainder = map(int, value.split(":"))
        return hours * 60 + remainder
    return sum(minutes(row["end_time"]) - minutes(row["start_time"]) for row in rows)


def calendar_date(value):
    """Accept only canonical YYYY-MM-DD, including real leap days."""
    try:
        parsed = date.fromisoformat(value)
        if parsed.isoformat() == value:
            return parsed
    except (TypeError, ValueError):
        pass
    raise ValueError("Choose a valid calendar date.")


def select_date():
    try:
        st.session_state.chosen = calendar_date(st.session_state.desk_calendar.selection)
    except ValueError as error:
        st.session_state.calendar_error = str(error)


def day_rows(chosen, path):
    index = chosen.weekday()
    if index >= len(db.WEEKDAYS):
        return []
    return db.get_timetable(day=db.WEEKDAYS[index], db_path=path)


def overview(path):
    now = datetime.now(tools.CAMPUS)
    rows = db.get_timetable(db_path=path)
    item = tools.next_occurrence(rows, now)
    weekday = db.WEEKDAYS[now.weekday()] if now.weekday() < 5 else None
    today = sum(row["day"] == weekday for row in rows)
    boundary = now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
    if item:
        start = datetime.fromisoformat(item["local_date"] + "T" + item["start_time"])
        boundary = min(boundary, start.replace(tzinfo=tools.CAMPUS))
    chosen = st.session_state.get("chosen")
    hero(key="desk_calendar", on_boundary_change=lambda: None, on_selection_change=select_date, data={
        "now": now.timestamp() * 1000, "boundary": boundary.timestamp() * 1000,
        "today": now.date().isoformat(), "selected": chosen.isoformat() if chosen else None,
        "weekdays": sorted({db.WEEKDAYS.index(row["day"]) for row in rows}),
        "storage": st.session_state.setdefault("calendar_id", "desk-" + secrets.token_hex(8)),
    })
    if "calendar_error" in st.session_state:
        st.warning(st.session_state.pop("calendar_error"))
    if chosen:
        st.html(f'<div class="preview"><small>Recurring weekly schedule</small>'
                f'<div>{chosen:%A, %d %B %Y}</div></div>')
        sessions = day_rows(chosen, path)
        if sessions:
            session_table(sessions)
        else:
            st.html('<div class="result empty">No classes scheduled for this day.</div>')
    elif item:
        occurrence = datetime.fromisoformat(item["local_date"])
        st.html(f"""<div class="preview next-class"><small>Next class · {escape(item['course_code'])}</small>
            <div>{escape(item['course_name'])}</div>
            {occurrence:%A, %d %b} &nbsp; / &nbsp; {item['start_time']}–{item['end_time']}
            &nbsp; / &nbsp; Room {escape(item['room'])}</div>""")
    else:
        st.html('<div class="preview"><div>No upcoming classes</div></div>')
    with st.container(horizontal=True, horizontal_alignment="center", key="actions"):
        if chosen:
            st.button("Back to next class", on_click=st.session_state.pop, args=("chosen", None))
        st.button("Ask Assistant", type="primary", on_click=navigate, args=("Assistant",))
        st.button("View Timetable", on_click=navigate, args=("Timetable",))
        if not item:
            st.button("Add Class", on_click=navigate, args=("Add Class",))
    stats = [
        ("Today's classes", today, weekday),
        ("Weekly lecture hours", weekly_minutes(rows), "Week"),
        ("Registered courses", len(db.list_courses(path)), None),
        ("Weekly classes", len(rows), "Week"),
    ]
    tiles(key="summary_tiles", data={"tiles": stats, "enter": st.session_state.entering},
          on_view_change=open_tile)


def local_time(timestamp):
    instant = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    return instant.astimezone(tools.CAMPUS).strftime("%d %b %Y · %H:%M:%S IST")


def details(entry):
    st.caption(f"{local_time(entry['timestamp'])} · {entry['mode']}")
    st.text(f"Tool: {entry['tool_name']}   /   Status: {entry['status']}")
    rejected = entry["status"] == "validation_failure"
    st.caption("Submitted arguments · not executed" if rejected else "Arguments")
    st.json(entry["arguments"])
    st.caption("Saved result" if "result" in entry else "Returned records")
    st.json(entry["result"] if "result" in entry else entry["records"])


def example(text):
    st.session_state.question = text
    st.session_state.pop("response", None)


def ask_screen(path):
    title("Ask your timetable.")
    with st.form("query", border=False):
        with st.container(horizontal=True, vertical_alignment="bottom"):
            question = st.text_input("Question", key="question", placeholder="Ask about a course, day or room")
            submitted = st.form_submit_button("Ask", type="primary", key="ask")
    if submitted:
        with st.spinner("Checking your timetable…"):
            st.session_state.response = assistant.ask(question, db_path=path)
    response = st.session_state.get("response")
    if response:
        status = response["status"]
        reveal = "reveal" if submitted else ""
        st.html(f'<section class="result {status} {reveal}"><small>{STATUS[status]}</small>'
                f'{escape(response["answer"])}</section>')
        if "history_warning" in response:
            st.warning(response["history_warning"])
        with st.expander("Execution Details"):
            details(response)
    with st.expander("Example questions", expanded=not response):
        with st.container(key="suggestions"):
            for offset in (0, 2):
                for col, query in zip(st.columns(2), EXAMPLES[offset:offset+2]):
                    col.button(query, width="stretch", on_click=example, args=(query,))
    with st.expander("Tool definitions"):
        st.code("\n\n".join(inspect.getsource(fn) for fn in assistant.REGISTRY.values()),
                language="python", wrap_lines=True)


def course_options(path):
    return {c["course_code"]: f"{c['course_code']} · {c['course_name']}"
            for c in db.list_courses(path)}


def timetable(path):
    title("Weekly Schedule")
    options = course_options(path)
    with st.container(horizontal=True, vertical_alignment="bottom"):
        day = st.radio("Weekday", ["Week", *db.WEEKDAYS], horizontal=True, key="weekday")
        code = st.selectbox("Course", ["All courses", *options], key="subject",
                            format_func=lambda key: options.get(key, key), width=340)
    rows = db.get_timetable(db_path=path)
    upcoming = tools.next_occurrence(rows)
    filters = (day, code)
    animate = st.session_state.entering or st.session_state.get("filters") != filters
    st.session_state.filters = filters
    for weekday in db.WEEKDAYS if day == "Week" else [day]:
        sessions = [r for r in rows if r["day"] == weekday
                    and (code == "All courses" or r["course_code"] == code)]
        st.html(f'<h2 class="weekday">{weekday}</h2>')
        if not sessions:
            prefix = "" if code == "All courses" else code + " "
            st.html(f'<div class="result empty reveal">No {escape(prefix)}classes on {weekday}.</div>')
            continue
        session_table(sessions, upcoming, animate)


def session_table(sessions, upcoming=None, animate=False):
    table = ('<div class="session legend"><span>Time</span><span>Code</span>'
             '<span>Course</span><span>Faculty</span><span>Room</span></div>')
    for index, row in enumerate(sessions):
        is_next = upcoming and row["schedule_id"] == upcoming["schedule_id"]
        marker = "<b>Next</b>" if is_next else ""
        table += f"""<div class="session {'upcoming' if is_next else ''} {'arrive' if animate else ''}"
            style="--delay:{min(index, 6)*55}ms">
            <span>{row['start_time']}–{row['end_time']} {marker}</span>
            <span>{escape(row['course_code'])}</span><strong>{escape(row['course_name'])}</strong>
            <span>{escape(row['faculty_name'])}</span><span>{escape(row['room'])}</span></div>"""
    st.html(table)


def clear_form():
    for key in ("class_code", "class_day", "start", "end", "room"):
        st.session_state.pop(key, None)


def add_class(path):
    title("Add Class")
    options = course_options(path)
    if not options:
        st.info("No courses available. Load the sample week with python -m scripts.seed.")
        return
    with st.form("new_class", border=False):
        left, right = st.columns(2)
        code = left.selectbox("Course", list(options), index=None, format_func=options.get,
                              placeholder="Select course", key="class_code")
        day = right.selectbox("Weekday", db.WEEKDAYS, index=None, key="class_day",
                              placeholder="Select weekday")
        left, middle, right = st.columns(3)
        start = left.text_input("Start time", placeholder="HH:MM", key="start")
        end = middle.text_input("End time", placeholder="HH:MM", key="end")
        room = right.text_input("Room number", placeholder="e.g. B12", key="room")
        st.caption("Use 24-hour time. Classes can meet back to back, but cannot overlap.")
        with st.container(horizontal=True):
            save = st.form_submit_button("Save Class", type="primary")
            st.form_submit_button("Clear", on_click=clear_form)
    if save:
        try:
            db.add_class(code, day, start, end, room, db_path=path)
        except ValueError as error:
            st.html(f'<section role="alert" class="result validation_failure reveal">'
                    f'<small>Check your class</small>{escape(str(error))}</section>')
        except sqlite3.Error:
            st.error("Couldn’t save the class. Please try again.")
        else:
            st.html(f'<section class="result success reveal"><small>Class saved</small>'
                    f'{escape(code)} · {day} · {escape(start)}–{escape(end)} · '
                    f'Room {escape(room.strip().upper())}</section>')
            st.button(f"View {day}", on_click=navigate, args=("Timetable", day))


def history_screen(path):
    title("Execution History")
    entries = history.get_history(path)
    if not entries:
        st.write("No questions yet.")
        st.button("Ask Assistant", on_click=navigate, args=("Assistant",))
    for entry in entries:
        status = entry["status"]
        st.html(f'<div class="log {status}"><small>{local_time(entry["timestamp"])}'
                f' &nbsp; / &nbsp; {STATUS[status]}</small>'
                f'{escape(entry["user_question"]) or "Blank question"}</div>')
        with st.expander(f"#{entry['execution_id']} · {entry['tool_name']} · Details"):
            details(entry)
