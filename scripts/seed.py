"""Run python -m scripts.seed from the project root to set up the fictional week."""

from db import DB_PATH, connection, initialize_database, insert_session, list_courses, get_timetable

COURSES = [
    ("CS101", "Python Programming", "Mira Sen"),
    ("CS102", "Database Management Systems", "Ravi Das"),
    ("CS103", "Data Structures", "Leena Roy"),
    ("CS104", "Computer Networks", "Noor Ali"),
    ("CS105", "Operating Systems", "Dev Shah"),
]

SLOTS = [("09:00", "10:00"), ("11:00", "12:00"), ("14:00", "15:00")]
WEEK = {
    "Monday": [("CS101", "B12"), ("CS102", "C04"), ("CS103", "A21")],
    "Tuesday": [("CS104", "D03"), ("CS105", "A10"), ("CS101", "B14")],
    "Wednesday": [("CS102", "C04"), ("CS103", "A21"), ("CS104", "D03")],
    "Thursday": [("CS105", "A10"), ("CS101", "B12"), ("CS102", "C08")],
    "Friday": [("CS103", "A21"), ("CS104", "D03"), ("CS105", "A10")],
}


def seed_database(db_path=DB_PATH):
    """Load missing sample data atomically, preserving user classes and history."""
    initialize_database(db_path)
    with connection(db_path) as conn:
        conn.execute("BEGIN IMMEDIATE")
        for code, name, faculty in COURSES:
            existing = conn.execute(
                "SELECT course_name, faculty_name FROM courses WHERE course_code = ?",
                (code,),
            ).fetchone()
            if existing:
                if tuple(existing) != (name, faculty):
                    raise ValueError(f"{code} already exists with different course details.")
                continue
            conn.execute(
                "INSERT INTO courses (course_code, course_name, faculty_name) VALUES (?, ?, ?)",
                (code, name, faculty),
            )

        for day, sessions in WEEK.items():
            for (start, end), (code, room) in zip(SLOTS, sessions, strict=True):
                insert_session(conn, code, day, start, end, room, seed=True)


if __name__ == "__main__":
    seed_database()
    print(DB_PATH)
    print(f"{len(list_courses())} courses, {len(get_timetable())} timetable records")
