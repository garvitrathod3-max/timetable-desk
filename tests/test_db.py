"""Backend integration tests. Each case gets a separate on-disk SQLite database."""

import sqlite3
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

import db
from history import get_history, save_history
from scripts.seed import seed_database


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "test.db"
        seed_database(self.path)

    def rows(self, course_code=None, day=None):
        return db.get_timetable(course_code, day, db_path=self.path)

    def add(self, *fields):
        return db.add_class(*fields, db_path=self.path)

    def test_schema_and_primary_keys(self):
        columns = {
            "courses": "course_id course_code course_name faculty_name",
            "timetable": "schedule_id course_code day start_time end_time room",
            "execution_history": "execution_id timestamp user_question tool_name arguments result status mode",
        }
        with db.connection(self.path) as conn:
            for table, expected in columns.items():
                info = conn.execute("SELECT * FROM pragma_table_info(?)", (table,)).fetchall()
                self.assertEqual([field["name"] for field in info], expected.split())
                self.assertEqual([f["name"] for f in info if f["pk"]], expected.split()[:1])
            key = conn.execute("PRAGMA foreign_key_list(timetable)").fetchone()
            self.assertEqual((key["table"], key["from"], key["to"]),
                             ("courses", "course_code", "course_code"))

    def test_sqlite_constraints_on_new_connections(self):
        for _ in range(2):
            with db.connection(self.path) as conn:
                self.assertEqual(conn.execute("PRAGMA foreign_keys").fetchone()[0], 1)
                with self.assertRaises(sqlite3.IntegrityError):
                    conn.execute("INSERT INTO courses VALUES (NULL, ?, ?, ?)",
                                 ("CS101", "Another course", "Faculty"))
                for fields in [
                    ("CS999", "Monday", "15:00", "16:00", "Z1"),
                    ("CS101", "Sunday", "15:00", "16:00", "Z1"),
                    ("CS101", "Monday", "15:00", "24:00", "Z1"),
                    ("CS101", "Monday", "09:00", "10:00", "B12"),
                ]:
                    with self.subTest(fields=fields), self.assertRaises(sqlite3.IntegrityError):
                        conn.execute("INSERT INTO timetable VALUES (NULL, ?, ?, ?, ?, ?)", fields)

    def test_seed_repeatability_and_order(self):
        courses, week = db.list_courses(self.path), self.rows()
        self.assertEqual(len(courses), 5)
        self.assertEqual(courses[1]["course_name"], "Database Management Systems")
        self.assertEqual(len(week), 15)
        self.assertEqual([(r["day"], r["start_time"]) for r in week], [
            (day, start) for day in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
            for start in ("09:00", "11:00", "14:00")
        ])
        seed_database(self.path)
        self.assertEqual(db.list_courses(self.path), courses)
        self.assertEqual(self.rows(), week)

    def test_filters_and_join(self):
        row, = self.rows(" cs101 ", "monday")
        self.assertEqual((row["course_name"], row["faculty_name"], row["room"]),
                         ("Python Programming", "Mira Sen", "B12"))
        self.assertEqual([r["day"] for r in self.rows("CS101")],
                         ["Monday", "Tuesday", "Thursday"])
        self.assertEqual([r["course_code"] for r in self.rows(day="Friday")],
                         ["CS103", "CS104", "CS105"])

    def test_empty_lookup_and_invalid_filters(self):
        self.assertEqual(self.rows("CS101", "Friday"), [])
        for code, day in [("", None), ("CS999", "Monday"), (None, "Saturday")]:
            with self.assertRaises(ValueError):
                self.rows(code, day)

    def test_adjacent_insertion_survives_setup(self):
        new_id = self.add(" cs104 ", "friday", "15:00", "16:00", " d03 ")
        seed_database(self.path)
        self.assertEqual(len(self.rows()), 16)
        last = self.rows("CS104", "Friday")[-1]
        self.assertEqual((last["schedule_id"], last["room"], last["start_time"]),
                         (new_id, "D03", "15:00"))

    def test_earlier_insert_sorts_by_time(self):
        self.add("CS102", "Monday", "08:00", "09:00", "C04")
        self.assertEqual(self.rows()[0]["start_time"], "08:00")

    def test_required_fields(self):
        for index in range(5):
            for missing in [None, "  ", 1]:
                fields = ["CS102", "Friday", "15:00", "16:00", "B12"]
                fields[index] = missing
                with self.subTest(fields=fields), self.assertRaises(ValueError):
                    self.add(*fields)
        self.assertEqual(len(self.rows()), 15)

    def test_invalid_code_day_and_times(self):
        for code, day, start, end in [
            ("CS999", "Friday", "15:00", "16:00"),
            ("CS101' OR 1=1 --", "Friday", "15:00", "16:00"),
            ("CS101", "Sunday", "15:00", "16:00"),
            ("CS101", "Friday", "7:00", "08:00"),
            ("CS101", "Friday", "15:60", "17:00"),
            ("CS101", "Friday", "16:00", "24:00"),
            ("CS101", "Friday", "16:00", "16:00"),
            ("CS101", "Friday", "17:00", "16:00"),
        ]:
            with self.subTest(code=code, day=day, start=start, end=end):
                with self.assertRaises(ValueError):
                    self.add(code, day, start, end, "C04")
        self.assertEqual(len(self.rows()), 15)

    def test_duplicate_before_overlap(self):
        with self.assertRaisesRegex(ValueError, "already on the timetable"):
            self.add("cs101", "Monday", "09:00", "10:00", " b12 ")
        self.assertEqual(len(self.rows()), 15)

    def test_cohort_conflicts_even_in_other_rooms(self):
        for start, end in [("09:30", "10:30"), ("08:30", "10:30"), ("09:15", "09:45")]:
            with self.assertRaisesRegex(ValueError, "CS101 already meets"):
                self.add("CS104", "Monday", start, end, "D03")
        self.assertEqual(len(self.rows()), 15)

    def test_conflicting_seed_rolls_back(self):
        other = self.path.with_name("partial.db")
        db.initialize_database(other)
        with db.connection(other) as conn:
            conn.execute("INSERT INTO courses VALUES (NULL, ?, ?, ?)", ("ART", "Art", "Kim"))
        db.add_class("ART", "Friday", "14:30", "15:00", "X1", db_path=other)
        with self.assertRaisesRegex(ValueError, "ART already meets"):
            seed_database(other)
        self.assertEqual(len(db.list_courses(other)), 1)
        self.assertEqual([r["course_code"] for r in db.get_timetable(db_path=other)], ["ART"])

    def test_history_snapshot_and_order_survive_setup(self):
        self.assertEqual(get_history(self.path), [])
        args = {"course_code": "CS101", "day": "Monday"}
        result = self.rows(**args)
        question = "When's Python on Monday?"
        first = save_history(question, "get_timetable", args, result, "success",
                             mode="Model Connected", db_path=self.path)
        result.clear()
        second = save_history("", "unselected", {}, {"error": "Enter a question."},
                              "validation_failure", db_path=self.path)
        seed_database(self.path)
        newest, older = get_history(self.path)
        self.assertEqual([newest["execution_id"], older["execution_id"]], [second, first])
        self.assertEqual(newest["result"], {"error": "Enter a question."})
        self.assertEqual(newest["mode"], "Mock Mode")
        self.assertEqual(older["user_question"], question)
        self.assertEqual(older["tool_name"], "get_timetable")
        self.assertEqual(older["arguments"], args)
        self.assertEqual(older["result"], self.rows(**args))
        self.assertEqual(older["status"], "success")
        self.assertEqual(older["mode"], "Model Connected")
        datetime.strptime(older["timestamp"], "%Y-%m-%dT%H:%M:%S.%fZ")

    def test_invalid_history_is_not_saved(self):
        with self.assertRaises(ValueError):
            save_history("Courses?", "list_courses", [], [], "empty", db_path=self.path)
        with self.assertRaises(sqlite3.IntegrityError):
            save_history("Courses?", "list_courses", {}, [], "invalid", db_path=self.path)
        self.assertEqual(get_history(self.path), [])
