"""SQLite storage for a single cohort's recurring weekly timetable."""

import re
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "timetable.db"
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")


@contextmanager
def connection(db_path=DB_PATH):
    """Commit on success, roll back on error and always close the connection."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        with conn:
            yield conn


def initialize_database(db_path=DB_PATH):
    """Create missing tables without replacing existing data."""
    schema = (ROOT / "schema.sql").read_text(encoding="utf-8")
    with connection(db_path) as conn:
        conn.executescript(schema)


def list_courses(db_path=DB_PATH):
    """Return the catalogue ordered by course code."""
    with connection(db_path) as conn:
        return [dict(row) for row in conn.execute(
            "SELECT course_code, course_name, faculty_name FROM courses ORDER BY course_code"
        )]


def _required(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} is required.")
    return value.strip()


def _weekday(value):
    day = _required(value, "Weekday").title()
    if day not in WEEKDAYS:
        raise ValueError("Choose a weekday from Monday to Friday.")
    return day


def _course(conn, value):
    code = _required(value, "Course code").upper()
    if not conn.execute("SELECT 1 FROM courses WHERE course_code = ?", (code,)).fetchone():
        raise ValueError("Choose a registered course code.")
    return code


def _time(value, label):
    value = _required(value, label)
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
        raise ValueError(f"{label} must use 24-hour HH:MM.")
    return value


def get_timetable(course_code=None, day=None, *, db_path=DB_PATH):
    """Return joined rows for a week, course, day or course/day pair."""
    with connection(db_path) as conn:
        filters = {
            "code": _course(conn, course_code) if course_code is not None else None,
            "day": _weekday(day) if day is not None else None,
        }
        rows = conn.execute("""
            SELECT t.schedule_id, t.course_code, c.course_name, c.faculty_name,
                   t.day, t.start_time, t.end_time, t.room
            FROM timetable AS t JOIN courses AS c ON c.course_code = t.course_code
            WHERE (:code IS NULL OR t.course_code = :code)
              AND (:day IS NULL OR t.day = :day)
            ORDER BY CASE t.day
                WHEN 'Monday' THEN 1 WHEN 'Tuesday' THEN 2 WHEN 'Wednesday' THEN 3
                WHEN 'Thursday' THEN 4 WHEN 'Friday' THEN 5 END,
                t.start_time, t.schedule_id
        """, filters)
        return [dict(row) for row in rows]


def insert_session(conn, course_code, day, start_time, end_time, room, *, seed=False):
    """Validate and insert within the caller's write transaction. Skip seed repeats."""
    code = _course(conn, course_code)
    day = _weekday(day)
    start = _time(start_time, "Start time")
    end = _time(end_time, "End time")
    room = _required(room, "Room").upper()
    if end <= start:
        raise ValueError("End time must be after start time.")

    values = (code, day, start, end, room)
    duplicate = conn.execute("""
        SELECT schedule_id FROM timetable
        WHERE course_code = ? AND day = ? AND start_time = ? AND end_time = ? AND room = ?
    """, values).fetchone()
    if duplicate:
        if seed:
            return duplicate["schedule_id"]
        raise ValueError("This class is already on the timetable.")

    # The cohort is shared across rooms. Touching endpoints are allowed.
    conflict = conn.execute("""
        SELECT course_code, start_time, end_time FROM timetable
        WHERE day = ? AND start_time < ? AND end_time > ?
        ORDER BY start_time LIMIT 1
    """, (day, end, start)).fetchone()
    if conflict:
        raise ValueError(
            f"{conflict['course_code']} already meets {day} "
            f"{conflict['start_time']}–{conflict['end_time']}. Choose another time."
        )

    cursor = conn.execute("""
        INSERT INTO timetable (course_code, day, start_time, end_time, room)
        VALUES (?, ?, ?, ?, ?)
    """, values)
    return cursor.lastrowid


def add_class(course_code, day, start_time, end_time, room, *, db_path=DB_PATH):
    """Save one session and return its ID. Invalid fields raise ValueError."""
    with connection(db_path) as conn:
        # Reserve the writer before checking for conflicts with other saves.
        conn.execute("BEGIN IMMEDIATE")
        return insert_session(conn, course_code, day, start_time, end_time, room)
