"""End-to-end offline questions with isolated SQLite files and controlled clocks."""

import sqlite3
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
import db
import history
import tools
from scripts.seed import seed_database


class AssistantTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "assistant.db"
        seed_database(self.path)

    def ask(self, question, now=None):
        response = assistant.ask(question, db_path=self.path, now=now)
        self.assertEqual(response["mode"], "Mock Mode")
        return response

    def test_next_python(self):
        response = self.ask("When is my next Python lecture?", datetime(2026, 12, 7, 8, 30))
        self.assertEqual(response["tool_name"], "get_next_class")
        self.assertEqual(response["arguments"], {"course_code": "CS101"})
        self.assertEqual(response["records"][0]["local_date"], "2026-12-07")
        self.assertIn("Monday 2026-12-07, 09:00–10:00 in B12", response["answer"])

    def test_dbms_shows_every_session(self):
        response = self.ask("Where is the DBMS class?")
        self.assertEqual(response["tool_name"], "get_timetable")
        self.assertEqual(response["arguments"], {"course_code": "CS102"})
        self.assertEqual(len(response["records"]), 3)
        self.assertEqual(len(response["answer"].splitlines()), 3)
        for session in ["Monday, 11:00–12:00 in C04", "Wednesday, 09:00–10:00 in C04",
                        "Thursday, 14:00–15:00 in C08"]:
            self.assertIn(session, response["answer"])

    def test_friday(self):
        response = self.ask("Show my classes on Friday.")
        self.assertEqual(response["tool_name"], "get_classes_by_day")
        self.assertEqual(response["arguments"], {"day": "Friday"})
        self.assertEqual([r["course_code"] for r in response["records"]],
                         ["CS103", "CS104", "CS105"])

    def test_catalogue(self):
        response = self.ask("List all available courses.")
        self.assertEqual(response["tool_name"], "list_courses")
        self.assertEqual(response["arguments"], {})
        self.assertEqual(response["records"], db.list_courses(self.path))
        self.assertIn("Operating Systems", response["answer"])

    def test_names_aliases_and_codes(self):
        for term, code in [("Python Programming", "CS101"), ("dbms", "CS102"),
                           ("Data Structures", "CS103"), ("CN", "CS104"),
                           ("OS", "CS105"), ("cs101", "CS101")]:
            with self.subTest(term=term):
                response = self.ask(f"Where is the {term} class?")
                self.assertEqual(response["arguments"], {"course_code": code})
                self.assertEqual(response["status"], "success")

    def test_room_comes_from_current_rows(self):
        question = "When is cs101 on monday?"
        self.assertIn("B12", self.ask(question)["answer"])
        with db.connection(self.path) as conn:
            conn.execute("UPDATE timetable SET room = ? WHERE course_code = ? AND day = ?",
                         ("E11", "CS101", "Monday"))
        self.assertIn("E11", self.ask(question)["answer"])

    def test_invalid_requests_do_not_dispatch(self):
        spy = Mock()
        cases = [
            ("When is my next lecture?", "Enter a course code"),
            ("When is CS999 on Monday?", "Unknown course"),
            ("Show my classes on Saturday.", "Monday to Friday"),
            ("Show my classes on Funday.", "Monday to Friday"),
            ("Show my classes", "Which weekday"),
            ("  ", "Enter a timetable question"),
            ("What is the weather?", "Ask about"),
            ("Delete Python on Monday", "Ask about"),
            ("When is Python on Monday and Friday?", "one weekday"),
            ("Show Python and DBMS", "one course"),
        ]
        with patch.dict(assistant.REGISTRY, dict.fromkeys(assistant.REGISTRY, spy)):
            for question, feedback in cases:
                with self.subTest(question=question):
                    result = self.ask(question)
                    self.assertEqual(result["status"], "validation_failure")
                    self.assertIn(feedback, result["answer"])
                    self.assertEqual(result["records"], [])
        spy.assert_not_called()

    def test_untrusted_proposals_never_execute(self):
        cases = [
            None, [], {"tool": []}, {"tool": "add_class", "arguments": {}},
            {"tool": "list_courses", "arguments": {}, "answer": "invented"},
            {"tool": "get_timetable", "arguments": []},
            {"tool": "get_timetable", "arguments": {"day": "Monday"}},
            {"tool": "get_timetable", "arguments": {"course_code": ["CS101"]}},
            {"tool": "get_timetable", "arguments": {"course_code": "CS101", "day": None}},
            {"tool": "get_timetable", "arguments": {"course_code": "CS101", "day": ""}},
            {"tool": "get_timetable", "arguments": {"course_code": "CS101", "day": "Friday"}},
            {"tool": "get_timetable", "arguments": {"course_code": "CS101", "db_path": "x"}},
            {"tool": "get_next_class", "arguments": {"course_code": "CS101", "now": "x"}},
            {"tool": "get_classes_by_day", "arguments": {"day": "Monday"}},
            {"tool": "list_courses", "arguments": {"day": "Monday"}},
        ]
        spy = Mock()
        with patch.dict(assistant.REGISTRY, dict.fromkeys(assistant.REGISTRY, spy)):
            for proposal in cases:
                with self.subTest(proposal=proposal), patch(
                    "selector.select_tool", return_value=proposal
                ):
                    result = self.ask("When is CS101 on Monday?")
                    self.assertEqual(result["status"], "validation_failure")
        spy.assert_not_called()
        self.assertEqual(len(history.get_history(self.path)), len(cases))

    def test_success_rejection_and_empty_history(self):
        responses = [self.ask(q) for q in [
            "When is CS101 on Monday?", "Show my classes on Saturday.",
            "When is CS101 on Friday?",
        ]]
        self.assertEqual([r["status"] for r in responses], ["success", "validation_failure", "empty"])
        self.assertEqual(responses[2]["answer"], "No CS101 classes on Friday.")
        self.assertEqual(responses[2]["records"], [])
        entries = history.get_history(self.path)
        self.assertEqual(len(entries), 3)
        for saved, response in zip(entries, reversed(responses)):
            for key in ("timestamp", "tool_name", "arguments", "status", "execution_id", "mode"):
                self.assertEqual(saved[key], response[key])
            self.assertEqual(saved["user_question"], response["question"])
            if saved["status"] == "validation_failure":
                self.assertEqual(saved["result"], {"error": response["answer"]})
            else:
                self.assertEqual(saved["result"], response["records"])

    def test_start_boundary_timezone_and_week_rollover(self):
        for now, expected_date, expected_start in [
            (datetime(2026, 12, 7, 9), "2026-12-08", "14:00"),
            (datetime(2026, 12, 7, 3, 30, tzinfo=timezone.utc), "2026-12-08", "14:00"),
            (datetime(2026, 12, 10, 11, 1), "2026-12-14", "09:00"),
            (datetime(2026, 12, 12, 12), "2026-12-14", "09:00"),
        ]:
            with self.subTest(now=now):
                row, = tools.get_next_class("CS101", db_path=self.path, now=now)
                self.assertEqual((row["local_date"], row["start_time"]),
                                 (expected_date, expected_start))

    def test_course_without_sessions(self):
        with db.connection(self.path) as conn:
            conn.execute("INSERT INTO courses VALUES (NULL, ?, ?, ?)", ("CS200", "Logic", "Kim"))
        response = self.ask("When is my next Logic lecture?")
        self.assertEqual(response["status"], "empty")
        self.assertEqual(response["records"], [])

    def test_execution_error_logged(self):
        with patch("db.get_timetable", side_effect=sqlite3.OperationalError("internal detail")):
            response = self.ask("When is CS101 on Monday?")
        saved, = history.get_history(self.path)
        self.assertEqual(response["status"], "execution_error")
        self.assertEqual(saved["status"], "execution_error")
        self.assertEqual(saved["result"], {"error": response["answer"]})
        self.assertNotIn("internal detail", response["answer"])

    def test_history_failure_preserves_answer(self):
        with patch("history.save_history", side_effect=sqlite3.OperationalError()):
            response = self.ask("When is CS101 on Monday?")
        self.assertEqual(response["status"], "success")
        self.assertIn("B12", response["answer"])
        self.assertIn("history_warning", response)

    def test_credential_like_question_is_redacted(self):
        response = self.ask("API_KEY=fictional-example")
        self.assertEqual(response["status"], "validation_failure")
        self.assertNotIn("fictional-example", str(history.get_history(self.path)))
