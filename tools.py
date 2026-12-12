"""Read-only timetable tools. Python supplies db_path and now, never the selector."""

from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

import db

CAMPUS = ZoneInfo("Asia/Kolkata")


def get_timetable(course_code, day=None, *, db_path=db.DB_PATH):
    """Return a registered course's sessions for one weekday or the whole week."""
    if course_code is None:
        raise ValueError("Enter a course code.")
    return db.get_timetable(course_code, day, db_path=db_path)


def list_courses(*, db_path=db.DB_PATH):
    """Take no student arguments. Return codes, course names and faculty in code order."""
    return db.list_courses(db_path)


def get_next_class(course_code, *, db_path=db.DB_PATH, now=None):
    """Return the next session for a registered code with local_date, or an empty list."""
    rows = get_timetable(course_code, db_path=db_path)
    upcoming = next_occurrence(rows, now)
    return [upcoming] if upcoming else []


def get_classes_by_day(day, *, db_path=db.DB_PATH):
    """Return all joined sessions on a Monday–Friday weekday in start-time order."""
    if day is None:
        raise ValueError("Enter a weekday.")
    return db.get_timetable(day=day, db_path=db_path)


def next_occurrence(rows, now=None):
    """Find the earliest strictly future start. Naive test clocks use campus time."""
    if now is None:
        now = datetime.now(CAMPUS)
    elif now.tzinfo is None:
        now = now.replace(tzinfo=CAMPUS)
    else:
        now = now.astimezone(CAMPUS)

    candidates = []
    for row in rows:
        offset = (db.WEEKDAYS.index(row["day"]) - now.weekday()) % 7
        date = now.date() + timedelta(days=offset)
        start = datetime.combine(date, time.fromisoformat(row["start_time"]), CAMPUS)
        if start <= now:
            start += timedelta(days=7)
        candidates.append((start, row["schedule_id"], row))

    if not candidates:
        return None
    start, _, row = min(candidates, key=lambda item: item[:2])
    return {**row, "local_date": start.date().isoformat()}
