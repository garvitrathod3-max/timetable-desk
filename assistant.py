"""Run one read-only question and save its outcome for Execution History."""

import re
import sqlite3

import db
import history
import selector
import tools
from validation import check_filters, parse_call, validate_arguments

# Never resolve a callable from arbitrary text or accept caller-supplied Python code.
REGISTRY = {
    "get_timetable": tools.get_timetable,
    "list_courses": tools.list_courses,
    "get_next_class": tools.get_next_class,
    "get_classes_by_day": tools.get_classes_by_day,
}


def format_answer(name, args, records):
    """Format every returned record, or explain the validated empty filter."""
    if name == "list_courses":
        if not records:
            return "No courses are registered."
        return "\n".join(
            f"{r['course_code']} — {r['course_name']} ({r['faculty_name']})" for r in records
        )
    if not records:
        course = f" {args['course_code']}" if "course_code" in args else ""
        day = f" on {args['day']}" if "day" in args else ""
        return f"No{course} classes{day}."

    lines = []
    for row in records:
        date = f" {row['local_date']}" if "local_date" in row else ""
        lines.append(
            f"{row['course_code']} — {row['course_name']}, {row['day']}{date}, "
            f"{row['start_time']}–{row['end_time']} in {row['room']}."
        )
    return "\n".join(lines)


def ask(question, *, db_path=db.DB_PATH, now=None):
    """Answer one student question. Only the host can supply the database and clock."""
    name, args, records = "unselected", {}, []
    question = question if isinstance(question, str) else ""
    try:
        if re.search(r"(?i)\b(?:api[_ -]?key|password|token|authorization)\s*[:=]|\bbearer\s+\S+", question):
            question = "[Possible credential removed]"
            raise ValueError("Remove any credentials and ask your timetable question again.")
        if not question.strip():
            raise ValueError("Enter a timetable question.")
        courses = db.list_courses(db_path)
        proposal = selector.select_tool(question, courses)
        name, args = parse_call(proposal)
        args = validate_arguments(name, args, courses)
        check_filters(question, args, courses)
        if name not in REGISTRY:
            raise ValueError("That tool is not supported.")
    except ValueError as error:
        status, answer = "validation_failure", str(error)
    except sqlite3.Error:
        status, answer = "execution_error", "I couldn’t load the courses. Please try again."
    else:
        runtime = {"db_path": db_path}
        if name == "get_next_class":
            runtime["now"] = now
        try:
            records = REGISTRY[name](**args, **runtime)
            answer = format_answer(name, args, records)
            status = "success" if records else "empty"
        except (sqlite3.Error, ValueError, RuntimeError):
            records = []
            status, answer = "execution_error", "I couldn’t load the timetable. Please try again."

    timestamp = history.utc_timestamp()
    result = records if status in ("success", "empty") else {"error": answer}
    response = {
        "mode": selector.MODE, "timestamp": timestamp, "question": question,
        "tool_name": name, "arguments": args, "records": records,
        "status": status, "answer": answer, "execution_id": None,
    }
    try:
        response["execution_id"] = history.save_history(
            question, name, args, result, status,
            mode=selector.MODE, db_path=db_path, timestamp=timestamp,
        )
    except sqlite3.Error:
        response["history_warning"] = "This question could not be saved to history."
    return response
