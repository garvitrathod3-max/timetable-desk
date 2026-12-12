"""Persistent snapshots of assistant requests, including rejected attempts."""

import json
from datetime import datetime, timezone

from db import DB_PATH, connection


def utc_timestamp():
    """Generate one UTC timestamp for the response and its stored snapshot."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def save_history(user_question, tool_name, arguments, result, status, *,
                 mode="Mock Mode", db_path=DB_PATH, timestamp=None):
    """Save a redacted question, argument object and rows or error. Return the ID."""
    if not isinstance(arguments, dict):
        raise ValueError("Arguments must be an object.")
    if not isinstance(result, (list, dict)):
        raise ValueError("Result must be a list of records or an error object.")

    timestamp = timestamp or utc_timestamp()
    values = (
        timestamp, user_question, tool_name,
        json.dumps(arguments, allow_nan=False),
        json.dumps(result, allow_nan=False),
        status, mode,
    )
    with connection(db_path) as conn:
        cursor = conn.execute("""
            INSERT INTO execution_history
                (timestamp, user_question, tool_name, arguments, result, status, mode)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, values)
        return cursor.lastrowid


def get_history(db_path=DB_PATH):
    """Read newest submissions first and decode their original JSON snapshots."""
    with connection(db_path) as conn:
        rows = conn.execute("""
            SELECT * FROM execution_history ORDER BY timestamp DESC, execution_id DESC
        """)
        entries = [dict(row) for row in rows]
    for entry in entries:
        entry["arguments"] = json.loads(entry["arguments"])
        entry["result"] = json.loads(entry["result"])
    return entries
