"""Offline question matching. Only propose a name and fields, never a result."""

import re

import db

MODE = "Mock Mode"
ALIASES = {
    "python programming": "python",
    "database management systems": "dbms",
    "data structures": "ds",
    "computer networks": "cn",
    "operating systems": "os",
}
UNSUPPORTED = "Ask about a course, a weekday, your next lecture or the list of courses."


def course_mentions(text, courses):
    # Retain unknown code-shaped tokens so they cannot turn into unfiltered queries.
    codes = {code.upper() for code in re.findall(r"\b[a-z]+[0-9]+\b", text)}
    remaining = text
    for course in courses:
        code = course["course_code"]
        name = course["course_name"].casefold()
        for term in (code.casefold(), name, ALIASES.get(name)):
            if not term:
                continue
            pattern = r"\b" + re.escape(term) + r"\b"
            if re.search(pattern, text):
                codes.add(code)
                remaining = re.sub(pattern, "", remaining)
    return codes, re.sub(r"\b[a-z]+[0-9]+\b", "", remaining)


def select_tool(question, courses):
    """Map supported wording to a single proposal using the current catalogue."""
    text = " ".join(re.findall(r"\w+", question.casefold()))
    words = set(text.split())
    if re.fullmatch(r"(?:(?:list|show)(?: me)? )?(?:all )?(?:available |registered |my )?courses", text):
        return {"tool": "list_courses", "arguments": {}}

    codes, remaining = course_mentions(text, courses)
    days = {day for day in (*db.WEEKDAYS, "Saturday", "Sunday") if day.lower() in words}
    if len(codes) > 1 or len(days) > 1:
        raise ValueError("Ask about one course and one weekday at a time.")

    # Reject unfamiliar filters and actions rather than dropping them.
    allowed = set(
        "when where what time room is are s my the next class classes lecture lectures "
        "on for show me all list timetable schedule do i have a any please course".split()
    )
    unknown = set(remaining.split()) - allowed - {day.lower() for day in days}
    if unknown and re.search(r"\bon \w+$", text) and text.split()[-1] in unknown:
        raise ValueError("Choose a weekday from Monday to Friday.")
    if unknown:
        raise ValueError(UNSUPPORTED)

    args = {}
    if codes:
        args["course_code"] = codes.pop()
    if days:
        args["day"] = days.pop()

    if "next" in words:
        if "day" in args:
            raise ValueError("Ask for the next lecture without specifying a day.")
        tool = "get_next_class"
    elif "course_code" in args:
        tool = "get_timetable"
    elif words & {"classes", "lectures", "schedule", "timetable"} or (
        "day" in args and len(words) == 1
    ):
        tool = "get_classes_by_day"
    elif words & {"class", "lecture", "course", "room"}:
        tool = "get_timetable"
    else:
        raise ValueError(UNSUPPORTED)
    return {"tool": tool, "arguments": args}
