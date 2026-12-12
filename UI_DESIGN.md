# Screen layouts and interactions

Planned wireframes. Example values assume the [seed week](DATABASE_DESIGN.md) at 08:30 on Monday 7 December 2026 in Asia/Kolkata. Runtime values must always use the database and current local time.

## Shared shell

~~~text
Timetable Desk                 OVERVIEW   ASSISTANT   TIMETABLE   ADD CLASS   HISTORY
COURSE TIMETABLE ASSISTANT     ━━━━━━━━                                      Mock Mode
──────────────────────────────────────────────────────────────────────────────────────
~~~

Use the [wordmark and grid](DESIGN_SYSTEM.md) on every route. Overview opens first. Keep page links on the right, the current link underlined, and the mode visible beside or below them. Show “Model Connected” only on confirmed connectivity. Explain fallback in a short adjacent line. Keep the recorded mode on old answers when the current mode changes.

On tablet move links below the brand and mode. On phones allow links to wrap in reading order, with the mode beside the wordmark. Keep full labels and visible focus. If native navigation collapses, retain the mode in the shared header. Use one h1 per route, meaningful field labels and text status feedback. Keyboard order follows reading order. Avoid fixed headers obscuring focus.

## 01 / Overview

~~~text
MONDAY, 7 DECEMBER 2026                                            08:30 IST

             Your         [folded calendar]         Week.

             NEXT CLASS     Python Programming · CS101
                            Today 09:00–10:00 · B12
                    [ Ask Assistant ]    View Timetable
────────────────────────────────────────────────────────────────────────────
TODAY'S CLASSES       WEEKLY LECTURE HOURS   REGISTERED COURSES    WEEKLY CLASSES
3                     15h                    5                     15
~~~

Reserve the middle of the hero for the calendar. Use a single accessible “Your Week.” heading. At phone widths place the intact heading above the object and use a two-by-two summary. Hover previews the calendar. Click or focus to engage, scroll or drag vertically, press Left or Right or activate either folded corner. Home or a double-click on the month selects today. Escape collapses the calendar.

Ask Assistant opens Assistant. View Timetable opens the full week without a course filter. Selecting a date replaces the next-class preview with that weekday’s recurring schedule. Weekends have an explicit empty state. Back to next class clears the selection. Sum whole lecture minutes before displaying hours and minutes. With no sessions show “No upcoming classes” and link to Add Class.

## 02 / Assistant

~~~text
Ask your timetable.                                             Mock Mode
QUESTION
[ When is CS101 on Monday?                                      ] [ Ask ]
Try a question                                        [ Show examples ]
─────────────────────────────────────────────────────────────────────────
CS101 meets Monday, 09:00–10:00 in B12.
09:00–10:00   CS101   Python Programming   Mira Sen   B12
[ Execution Details                                                   + ]
~~~

The mode in the sketch is the shared indicator. Use an eight-column reading area. Show examples initially as plain text buttons in two columns, collapsible after submission. Selection fills the question for review. Submit only on Ask or Enter. On narrow screens stack the field, button and examples.

- When is my next Python lecture?
- Where is the DBMS class?
- Show my classes on Friday.
- List all available courses.

| State | Response and next action |
| --- | --- |
| Initial | “Ask about a course, day or room.” No fabricated answer or log entry. |
| Loading | Replace the previous answer with “Checking your timetable…” and suppress repeat submission. |
| Success | Lead with a direct answer. Follow with ordered returned rows or a course list. |
| Missing | “Which course do you mean? Enter a code such as CS101.” Keep the question editable. |
| Invalid | “Choose Monday to Friday.” or “CS999 isn’t registered. List available courses.” |
| Empty | “No CS101 classes on Friday.” Offer the weekly view. |
| Failure | “I couldn’t load the timetable. Please try again.” Preserve input for manual retry. |

Expand Execution Details to see timestamp in IST, mode used, selected tool, validated arguments, returned database rows and status. Label rejected input “Not executed” and distinguish submitted values from validated ones. Never reuse stale rows after errors.

## 03 / Timetable

~~~text
Weekly Schedule
[ Week ]   Mon   Tue   Wed   Thu   Fri                     Course [ All ]
─────────────────────────────────────────────────────────────────────────
MONDAY
TIME          CODE    COURSE                 FACULTY        ROOM
09:00–10:00   CS101   Python Programming     Mira Sen       B12     NEXT
─────────────────────────────────────────────────────────────────────────
11:00–12:00   CS102   Database Management…   Ravi Das       C04
~~~

Use full, wrapping names in the product. Week shows five groups. Day selection replaces them with one group and underlines the active choice. Keep the selected course across day changes and offer All to clear. Order by weekday then start. Label the actual upcoming session “Next” with a forest left rule only if visible. Do not relabel the first filtered row. Display “No CS101 classes on Friday” or “No classes on Friday” as appropriate. On phones use time and room first, then code, name and faculty. Keep chronological reading order.

## 04 / Add Class

~~~text
Add Class
COURSE                                      WEEKDAY
[ Select course                         ]   [ Select day              ]
START TIME             END TIME             ROOM NUMBER
[ HH:MM           ]    [ HH:MM          ]   [                         ]
──────────────────────────────────────────────────────────────────────
[ Save Class ]   Clear
~~~

Use a centred eight-column form with empty initial fields, stacked on phones. Load course options from SQLite. With no courses, disable save and explain how to load the sample data. Clear resets values and feedback without writing. Keep values on error and place the message under the affected field. Check exact duplicates before overlaps.

| Field | Feedback |
| --- | --- |
| Missing value | “Select a course.” “Select a weekday.” “Enter a start time.” or “Enter an end time.” |
| Stale code or weekday | “Choose a registered course.” or “Choose Monday to Friday.” |
| Time | “Use HH:MM.” or “End time must be after start time.” |
| Room | “Enter a room number.” |
| Duplicate | “This class is already on the timetable.” |
| Overlap | “CS101 already meets Monday 09:00–10:00. Choose another time.” |

After commit show “CS104 saved for Friday, 15:00–16:00 in D03.” Link to that day and refresh Overview on return. On failure keep the draft and explain that nothing was saved.

## 05 / History

~~~text
Execution History
TIME (IST)        STUDENT QUESTION               TOOL             STATUS
07 Dec 08:30:00   When is CS101 on Monday?       get_timetable    Success
  Arguments    CS101 · Monday
  Result       09:00–10:00 · Python Programming · Mira Sen · B12
  Mode         Mock Mode
─────────────────────────────────────────────────────────────────────────
~~~

Newest first. Provide a native expander per execution with full timestamp, question, mode, tool, arguments, result snapshot and status. Collapsed rows summarise time, question, tool and status. On phones stack metadata beneath the question and wrap long values. Use success green for Success, graphite for Empty result, error text for Validation failure and Execution error, always with explicit labels. With no rows show “No questions yet” and Ask Assistant. A failed read has its own retry message. Opening details never reruns the tool.
