"""Calendar selections use only the recurring weekday schedule."""
import tempfile
import unittest
from datetime import date
from pathlib import Path

import db
from scripts.seed import seed_database
from ui import calendar_date, day_rows, weekly_minutes


class CalendarTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "calendar.db"
        seed_database(self.path)

    def test_strict_iso_and_leap_year(self):
        self.assertEqual(calendar_date("2028-02-29"), date(2028, 2, 29))
        for value in ("2027-02-29", "20261214", "2026-W51-1", None, 42, "2026-12-14T00:00"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                calendar_date(value)

    def test_recurrence_and_weekend(self):
        monday = day_rows(calendar_date("2026-12-14"), self.path)
        self.assertEqual([r["room"] for r in monday], ["B12", "C04", "A21"])
        self.assertEqual(monday, day_rows(date(2027, 1, 4), self.path))
        self.assertEqual(day_rows(date(2026, 12, 12), self.path), [])
        self.assertEqual(day_rows(date(2026, 12, 13), self.path), [])

    def test_live_minutes_and_day_after_insert(self):
        self.assertEqual(weekly_minutes(db.get_timetable(db_path=self.path)), 900)
        db.add_class("CS104", "Monday", "15:00", "15:45", "D03", db_path=self.path)
        self.assertEqual(weekly_minutes(db.get_timetable(db_path=self.path)), 945)
        db.add_class("CS104", "Monday", "15:45", "17:15", "D04", db_path=self.path)
        self.assertEqual(weekly_minutes(db.get_timetable(db_path=self.path)), 1035)
        rows = day_rows(date(2026, 12, 14), self.path)
        self.assertEqual([r["end_time"] for r in rows[-2:]], ["15:45", "17:15"])
