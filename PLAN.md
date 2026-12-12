# Timetable Desk delivery plan

Phases 1–6.5 are complete. The five Streamlit screens use the SQLite backend and rule-based Mock Mode assistant. Phase 6.5 adds the selectable desk calendar and weekly duration to the original motion phase. See TEST_PLAN.md for browser results. Final submission evidence remains future work.

## Assessment time budget

These are target allocations for a 150-minute assessment. Keep a single cohort, native Streamlit controls, local calendar and statistic components and a small standard-library test suite. Preserve validation, grounding, history, evidence and setup checks.

| Phase | Minutes | Deliverable and exit check | State |
| --- | ---: | --- | --- |
| 1. Requirements and workspace | 10 | Read the brief, establish Git, ignores and local Python environment | Complete |
| 2. Visual and system design | 15 | Five wireframes, palette, schema, tools, traceability, test cases and demo outline | Complete |
| 3. Storage and sample week | 15 | Standard-library SQLite, repeatable seed, schedule and history operations. Five courses and 15 sessions verified | Complete |
| 4. Tools and assistant | 25 | Four tools, Asia/Kolkata occurrence logic, validation, Mock Mode, history and formatting verified. No instructor contract available | Complete |
| 5. Streamlit interface | 30 | Five screens with native controls, local artwork and mode indicator verified in Brave | Complete |
| 6. Motion and verification | 15 | Interactive calendar, live IST clock, statistic tiles and motion across five screens. Browser walkthrough and automated suite passed | Complete |
| 7. Testing and debugging | Within testing allocation | Run the assessment cases and browser journey. Record observed results in TEST_RESULTS.md | Complete |
| 8. Report and setup | 10 | Finalise nine report sections, README.md, requirements.txt and prompt history. Verify a clean setup | Planned |
| 9. Screenshot evidence | 5 | Capture S1–S8 and embed readable captioned evidence | Planned |
| 10. Demo and script | 20 | Record a continuous silent walkthrough, check playback and align narration timestamps | Planned |
| 11. GitHub submission | 5 | Inspect tracked and staged content, commit and push when authorized. Verify evaluator access and delivery links | Planned |

Write tests and record prompts alongside implementation. Draft report notes and script cues as each feature is checked. Use a new local sample database for capture. Keep S1–S8 and the demo tied to the same source revision. Link large media from README.md if delivered separately.

## Ten-minute running order

Future outputs are demo/timetable-desk.mp4 with no audio track and demo/voice-over.md with spoken narration and corresponding start and end times. This is the shot plan. Adapt timestamps to final playback and verify silence, legibility and duration.

| Scene | Target time | On screen and narration cue |
| --- | --- | --- |
| D1 | 00:00–01:00 | Launch Overview. Explain the student problem, actual mode, current date, next class and counts |
| D2 | 01:00–02:00 | Compare the five courses and 15 SQLite sessions to Week and Friday. Show a course filter |
| D3 | 02:00–03:15 | Demonstrate a Monday conflict. Save CS104 Friday 15:00–16:00 D03, reload and show four Friday sessions |
| D4 | 03:15–05:00 | Ask about CS101 on Monday. Expand the selected tool and arguments. Match the B12 answer to the joined database record |
| D5 | 05:00–06:15 | Ask about DBMS rooms, list courses, show Friday and request the next Python lecture using the real clock |
| D6 | 06:15–07:30 | Try a missing code, CS999, Saturday and CS101 Friday. Explain the distinction between rejection and no match |
| D7 | 07:30–08:30 | Open History. Compare saved question, mode, arguments and result across successful and rejected entries |
| D8 | 08:30–10:00 | Trace selector, allowlist, parameter binding and formatting in source. Show test results, prompts, limitations and GitHub setup |

Review the viva path in D4 and D8. The student should be able to explain each function and why a rejected request never executes a tool.
