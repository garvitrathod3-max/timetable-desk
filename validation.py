"""Validate untrusted tool proposals before dispatch."""

import re

import db
from selector import course_mentions

# Each entry specifies required and optional keys. Runtime dependencies are private.
FIELDS = {
    "get_timetable": ({"course_code"}, {"day"}),
    "list_courses": (set(), set()),
    "get_next_class": ({"course_code"}, set()),
    "get_classes_by_day": ({"day"}, set()),
}


def parse_call(call):
    """Check structure before retaining any proposed fields in history."""
    if not isinstance(call, dict) or set(call) != {"tool", "arguments"}:
        raise ValueError("Expected one tool name and its arguments.")
    name, args = call["tool"], call["arguments"]
    if not isinstance(name, str) or name not in FIELDS:
        raise ValueError("That tool is not supported.")
    required, optional = FIELDS[name]
    if not isinstance(args, dict) or set(args) - required - optional:
        raise ValueError("Unexpected arguments for this tool.")
    if any(not isinstance(value, str) for value in args.values()):
        raise ValueError("Course codes and weekdays must be text.")
    return name, {key: value.strip() for key, value in args.items()}


def validate_arguments(name, args, courses):
    """Return normalized arguments, preserving the difference between blank and absent."""
    required, _ = FIELDS[name]
    clean = {}
    if "course_code" in required:
        code = args.get("course_code", "").upper()
        if not code:
            raise ValueError("Which course do you mean? Enter a course code.")
        if code not in {course["course_code"] for course in courses}:
            raise ValueError("Unknown course code. List available courses and try again.")
        clean["course_code"] = code
    if "day" in required or "day" in args:
        day = args.get("day", "").title()
        if not day:
            raise ValueError("Which weekday do you mean?")
        if day not in db.WEEKDAYS:
            raise ValueError("Choose a weekday from Monday to Friday.")
        clean["day"] = day
    return clean


def check_filters(question, args, courses):
    """A proposal must preserve the student's explicit course and weekday."""
    text = " ".join(re.findall(r"\w+", question.casefold()))
    codes, _ = course_mentions(text, courses)
    days = {d for d in (*db.WEEKDAYS, "Saturday", "Sunday") if d.lower() in text.split()}
    if codes != ({args["course_code"]} if "course_code" in args else set()):
        raise ValueError("The proposed course does not match your question.")
    if days != ({args["day"]} if "day" in args else set()):
        raise ValueError("The proposed weekday does not match your question.")
