# Development prompts

## Phase 1 — Requirements and setup

```text
Act as a Python software engineer. Read ASSESSMENT.txt in full. We are\
building Timetable Desk, a Course Timetable Assistant for a university\
AI-assisted software engineering assessment.\
\
Complete Phase 1 only. Set up the workspace and plan the project before\
implementing the application.\
\
1\. Create REQUIREMENTS.md. Map every requirement and all five grading\
&#x20;  categories to the file, test, screenshot, or demo scene that will\
&#x20;  demonstrate it. Mark each item as planned.\
2\. Create ARCHITECTURE.md. Sketch the SQLite schema and trace a student\
&#x20;  question through tool selection, Python validation, database lookup,\
&#x20;  answer formatting, and execution history. Describe how labelled\
&#x20;  rule-based mock mode works when the instructor API is unavailable.\
3\. Create PLAN.md with phases for the UI, database, assistant, testing,\
&#x20;  documentation, screenshots, GitHub submission, and the demo.\
&#x20;  The demo deliverables are a roughly 10-minute silent MP4 showing\
&#x20;  the working project and a matching timestamped voice-over script.\
4\. Create PROMPTS.md and save this prompt verbatim under\
&#x20;  "Phase 1 — Requirements and setup".\
5\. Create AGENTS.md with the assessment constraints and project\
&#x20;  conventions. Use Python 3.10+, Streamlit, SQLite, a local virtual\
&#x20;  environment, and Git. Keep the code readable enough for a viva.\
6\. Create .venv if needed, verify its Python version, and initialize\
&#x20;  Git if needed. Add .gitignore entries for .venv, .env, and Python\
&#x20;  cache files. Keep sample data reproducible with a seed script.\
\
Design direction\
Use a light academic dashboard with a warm off-white background,\
dark slate text, and a single deep teal accent. Plan four areas:\
Weekly Timetable, Ask, Add Class, and Execution History. Make the\
day, time, course, and room easy to scan. Keep the mock-mode label\
visible and use plain language for invalid inputs and empty results.\
\
Finish by listing the files created, the Python version in .venv,\
and the proposed screens. Stop before writing application code.
```

## Phase 2 — Premium UI/UX and System Design

```text
Complete Phase 2 of Timetable Desk — Course Timetable\
Tool-Calling Assistant.\
\
Act as a senior UI/UX designer, creative frontend developer,\
Python software architect and AI application engineer.\
\
Read all existing project files, including:\
\
\- ASSESSMENT.txt\
\- REQUIREMENTS.md\
\- ARCHITECTURE.md\
\- PLAN.md\
\- PROMPTS.md\
\- AGENTS.md\
\
Append this exact prompt to PROMPTS.md under\
"Phase 2 — Premium UI/UX and System Design".\
\
This phase focuses on detailed visual design, user experience,\
application architecture and tool workflow planning.\
\
Do not implement the application or database yet.\
\
\==================================================\
1\. VISUAL DESIGN DIRECTION\
\==================================================\
\
Carefully analyse the attached reference image.\
\
Use its minimalist editorial aesthetic as inspiration and\
create an original visual identity for Timetable Desk.\
\
This design direction supersedes previous colour palettes\
and visual design instructions.\
\
The application should feel like a professionally designed,\
premium digital product with a sophisticated academic identity.\
\
Design characteristics:\
\
\- Minimalist Swiss-inspired editorial design\
\- Warm off-white background\
\- Monochromatic colour palette\
\- Oversized typography\
\- Strong visual hierarchy\
\- Generous negative space\
\- Refined geometric layouts\
\- Thin architectural divider lines\
\- Subtle depth and shadows\
\- Carefully aligned content\
\- Small uppercase navigation labels\
\- Elegant interactive elements\
\- Smooth and restrained transitions\
\- Consistent spacing throughout the application\
\
Avoid generic dashboard templates, excessive rounded cards,\
unnecessary gradients, excessive shadows, decorative emojis,\
cluttered layouts and unnecessary visual elements.\
\
Every element should have a clear purpose.\
\
\==================================================\
2\. DESIGN SYSTEM\
\==================================================\
\
Define a reusable design system using the following direction.\
\
COLOUR PALETTE\
\
Primary background: #F2F1ED\
Secondary background: #E8E7E3\
Primary text: #1A1A1A\
Secondary text: #606060\
Primary accent: #263C32\
Borders and dividers: #D1D0CB\
Surface colour: #FAF9F6\
Success colour: #315D46\
Error colour: #A33932\
\
Ensure accessible text contrast throughout the application.\
\
TYPOGRAPHY\
\
Use a sophisticated combination of typography inspired\
by the reference image.\
\
Suggested fonts:\
\
\- Instrument Serif or Bodoni Moda for editorial headings\
\- Inter or Geist for interface elements and body text\
\- IBM Plex Mono for metadata, course codes and labels\
\
Use oversized display typography where appropriate,\
balanced with small, carefully spaced uppercase labels.\
\
Define:\
\
\- Heading sizes\
\- Body text sizes\
\- Font weights\
\- Letter spacing\
\- Line heights\
\- Responsive typography\
\- Font fallback options\
\
SPACING AND SHAPES\
\
\- Consistent 8px spacing system\
\- Generous desktop margins\
\- Thin 1px borders\
\- Minimal corner rounding\
\- Refined button proportions\
\- Balanced whitespace\
\- Consistent alignment across every screen\
\
\==================================================\
3\. BRAND IDENTITY\
\==================================================\
\
Application name: Timetable Desk\
Subtitle: Course Timetable Assistant\
\
Create a distinctive typographic wordmark.\
\
The brand should communicate:\
\
\- Organisation\
\- Intelligence\
\- Simplicity\
\- Precision\
\- Professionalism\
\
Use compact, understated branding in the navigation\
and expressive typography in the main content.\
\
\==================================================\
4\. APPLICATION NAVIGATION\
\==================================================\
\
Design a clean horizontal navigation system.\
\
Top left:\
Timetable Desk wordmark\
\
Top right:\
\
\- Overview\
\- Assistant\
\- Timetable\
\- Add Class\
\- History\
\
Include a small, clearly visible indicator showing\
the actual operating mode:\
\
\- Mock Mode\
\- Model Connected\
\
Use the appropriate label based on the application's\
real configuration and connection status.\
\
Design subtle active-page indicators and hover states.\
\
Plan how navigation will adapt to smaller screens.\
\
\==================================================\
5\. SCREEN 1 — OVERVIEW\
\==================================================\
\
This is the main landing screen and should create a\
strong first impression during evaluation.\
\
Use the attached image as inspiration for its composition.\
\
Design a central editorial hero section containing:\
\
\- Oversized heading such as "Your Week."\
\- Current date and weekday\
\- A distinctive central visual element representing\
&#x20; calendars, time or academic scheduling\
\- An elegant dark green or monochromatic 3D calendar,\
&#x20; abstract folded paper object or clock-inspired visual\
\- A clean next-class preview using actual timetable data\
\- A clear "Ask Assistant" action\
\- A secondary "View Timetable" action\
\
Consider a composition where oversized typography\
interacts visually with the central object while\
remaining readable.\
\
Below the hero section, include a minimal summary:\
\
\- Today's classes\
\- Next scheduled lecture\
\- Total registered courses\
\- Weekly class count\
\
Calculate all statistics from actual database records.\
\
Keep the layout spacious and visually balanced.\
\
The user should immediately understand the purpose\
of the application.\
\
\==================================================\
6\. SCREEN 2 — ASSISTANT\
\==================================================\
\
Design a premium natural-language query interface.\
\
Suggested heading:\
\
"Ask your timetable."\
\
Include:\
\
\- A large, elegant question input\
\- A minimal submit button\
\- Carefully styled example questions\
\- A visible operating mode indicator\
\- A clean answer area\
\- A loading state\
\- An empty state\
\- Validation feedback\
\
Example questions:\
\
\- When is my next Python lecture?\
\- Where is the DBMS class?\
\- Show my classes on Friday.\
\- List all available courses.\
\
Display responses using readable typography and\
structured timetable information.\
\
Include an expandable "Execution Details" section\
showing:\
\
\- Selected tool\
\- Validated arguments\
\- Returned database records\
\- Execution status\
\- Execution timestamp\
\
The answer must be generated from actual tool results.\
\
Design distinct states for successful queries,\
missing information, invalid inputs and empty results.\
\
\==================================================\
7\. SCREEN 3 — TIMETABLE\
\==================================================\
\
Create a professionally designed weekly timetable.\
\
Use a clean editorial layout with:\
\
\- Large "Weekly Schedule" heading\
\- Monday to Friday navigation\
\- Active weekday indicator\
\- Course filtering\
\- Chronologically ordered classes\
\- Thin horizontal separators\
\- Carefully aligned columns\
\- Clear empty-day feedback\
\
Each timetable record should display:\
\
\- Start time\
\- End time\
\- Course code\
\- Course name\
\- Faculty name\
\- Room number\
\
Use a subtle dark green accent to highlight the next\
scheduled class when applicable.\
\
Include a weekly overview and an individual day view.\
\
Ensure that all timetable records originate from SQLite.\
\
\==================================================\
8\. SCREEN 4 — ADD CLASS\
\==================================================\
\
Design a clean and professional data entry form.\
\
Include:\
\
\- Course selection\
\- Weekday selection\
\- Start time\
\- End time\
\- Room number\
\- Save Class button\
\- Clear or reset action\
\
Plan validation for:\
\
\- Missing required fields\
\- Invalid weekdays\
\- Invalid course codes\
\- Invalid time ranges\
\- Duplicate timetable records\
\- Conflicting class timings\
\- Empty room numbers\
\
Use precise inline validation messages and a clear\
confirmation when a class is successfully saved.\
\
\==================================================\
9\. SCREEN 5 — EXECUTION HISTORY\
\==================================================\
\
Design a minimal execution history interface.\
\
Display:\
\
\- Timestamp\
\- Student question\
\- Selected tool\
\- Arguments\
\- Result\
\- Execution status\
\
Show the latest records first.\
\
Include expandable details for individual executions.\
\
Use subtle status indicators for:\
\
\- Successful execution\
\- Validation failure\
\- Empty result\
\- Execution error\
\
Provide an appropriate empty state when there is\
no execution history.\
\
\==================================================\
10\. ANIMATIONS AND MICRO-INTERACTIONS\
\==================================================\
\
Plan subtle, premium interactions inspired by\
modern editorial websites.\
\
Consider:\
\
\- Smooth page entrance animations\
\- Gentle fade-in effects\
\- Subtle image movement\
\- Refined button hover transitions\
\- Underline navigation animations\
\- Smooth content appearance\
\- Input focus transitions\
\- Loading indicators\
\- Subtle movement of the central visual object\
\
Keep animations lightweight and purposeful.\
\
Use CSS transitions where practical.\
\
Respect reduced-motion preferences.\
\
Ensure that animations remain compatible with\
Streamlit's rerun behaviour.\
\
Prioritise application performance and reliability.\
\
\==================================================\
11\. STREAMLIT IMPLEMENTATION STRATEGY\
\==================================================\
\
The mandatory technology stack must be preserved:\
\
\- Python 3.10+\
\- Streamlit\
\- SQLite\
\- Python virtual environment\
\- Git and GitHub\
\
Plan how to achieve this visual design within Streamlit.\
\
Consider:\
\
\- Custom CSS\
\- Streamlit theme configuration\
\- Reusable UI functions\
\- Native Streamlit widgets\
\- HTML presentation components\
\- Local visual assets\
\- Responsive layouts\
\- Streamlit session state\
\- Consistent navigation\
\
Keep interactive functionality reliable and accessible.\
\
Avoid fragile CSS selectors wherever possible.\
\
Do not replace Streamlit with React, Next.js, Flask\
or another application framework.\
\
Identify any design limitations imposed by Streamlit\
and propose practical alternatives that preserve the\
intended visual identity.\
\
\==================================================\
12\. SYSTEM ARCHITECTURE\
\==================================================\
\
Design a simple, modular and maintainable architecture.\
\
Separate responsibilities for:\
\
\- Application entry point\
\- User interface\
\- Database operations\
\- Database initialisation\
\- Sample data\
\- Tool definitions\
\- Tool selection\
\- Input validation\
\- Tool execution\
\- Response generation\
\- Execution history\
\- Configuration\
\- Styling\
\- Testing\
\
Propose a clean directory structure suitable for an\
intermediate-level university project.\
\
Keep the architecture understandable enough for\
a student to explain during a viva.\
\
\==================================================\
13\. DATABASE DESIGN\
\==================================================\
\
Plan the SQLite database named timetable.db.\
\
Mandatory table 1: courses\
\
\- course_id\
\- course_code\
\- course_name\
\- faculty_name\
\
Mandatory table 2: timetable\
\
\- schedule_id\
\- course_code\
\- day\
\- start_time\
\- end_time\
\- room\
\
Plan an additional execution_history table containing:\
\
\- execution_id\
\- timestamp\
\- user_question\
\- tool_name\
\- arguments\
\- result\
\- status\
\
Define:\
\
\- Primary keys\
\- Foreign keys\
\- Data types\
\- Uniqueness constraints\
\- Validation constraints\
\- Relationships\
\- Parameterised SQL queries\
\
Plan at least 15 fictional timetable records across\
at least 4 courses and all 5 working days.\
\
Suggested courses:\
\
\- Python Programming\
\- Database Management Systems\
\- Data Structures\
\- Computer Networks\
\- Operating Systems\
\
Ensure sample data supports all required demonstration\
queries, including a valid query with no matching class.\
\
\==================================================\
14\. TOOL-CALLING AND AI WORKFLOW\
\==================================================\
\
Design the following Python tools:\
\
\- get_timetable(course_code, day)\
\- list_courses()\
\- get_next_class(course_code)\
\- get_classes_by_day(day)\
\
For each tool, document:\
\
\- Purpose\
\- Parameters\
\- Required arguments\
\- Optional arguments\
\- Return format\
\- Validation rules\
\- Example input\
\- Example output\
\
Design the complete execution workflow:\
\
Student question\
→ Tool selection\
→ Argument extraction\
→ Python validation\
→ Allowed tool verification\
→ Tool execution\
→ SQLite retrieval\
→ Grounded answer generation\
→ Execution history storage\
→ User interface response\
\
Use a strict allowlist of registered Python functions.\
\
Never allow arbitrary code execution.\
Never use eval() or exec() for model-generated content.\
\
Plan two operating modes:\
\
1\. Clearly labelled rule-based Mock Mode that works\
&#x20;  without an external API.\
\
2\. Optional instructor-provided LLM integration using\
&#x20;  environment variables for configuration.\
\
The application must remain fully demonstrable in\
Mock Mode.\
\
The model may propose a tool and arguments.\
Python must validate and execute the operation.\
\
Define next-class calculations using Asia/Kolkata\
timezone, current time and weekly rollover.\
\
\==================================================\
15\. TESTING AND DEMONSTRATION PLANNING\
\==================================================\
\
Prepare a table of test scenarios with expected outcomes.\
\
Include at least:\
\
1\. Valid course lookup\
2\. Missing course code\
3\. Invalid course code\
4\. Invalid weekday\
5\. Valid query with no scheduled class\
6\. List all courses\
7\. Friday timetable\
8\. Next Python lecture\
9\. Empty question\
10\. Unsupported question\
11\. Invalid time range\
12\. Duplicate timetable entry\
13\. Conflicting timetable entry\
14\. Successful class insertion\
15\. Execution history verification\
\
Identify which screens and interactions should be\
captured for assessment screenshot evidence.\
\
Include the additional requirement of a 10-minute\
silent demonstration video with a separate timestamped\
voice-over script.\
\
Plan the demonstration sequence around:\
\
\- Application overview\
\- Timetable management\
\- Natural-language queries\
\- Tool selection\
\- Validation\
\- Database retrieval\
\- Execution history\
\- Source code explanation\
\- Testing\
\
\==================================================\
16\. DOCUMENTATION DELIVERABLES\
\==================================================\
\
Create or update the following files:\
\
1\. DESIGN_SYSTEM.md\
&#x20;  Complete visual identity, colours, typography,\
&#x20;  spacing and interaction guidelines.\
\
2\. UI_DESIGN.md\
&#x20;  Screen-by-screen layouts, wireframes, navigation\
&#x20;  and user experience descriptions.\
\
3\. ARCHITECTURE.md\
&#x20;  System architecture and execution workflow.\
\
4\. DATABASE_DESIGN.md\
&#x20;  Database schema, relationships and sample data plan.\
\
5\. TOOL_DESIGN.md\
&#x20;  Tool definitions, parameters and validation workflow.\
\
6\. TEST_PLAN.md\
&#x20;  Test scenarios and expected outcomes.\
\
7\. REQUIREMENTS.md\
&#x20;  Updated mapping to the assessment requirements.\
\
8\. PLAN.md\
&#x20;  Updated implementation roadmap.\
\
9\. PROMPTS.md\
&#x20;  Preserve all previous prompts and append this\
&#x20;  complete prompt verbatim.\
\
10\. AGENTS.md\
&#x20;   Update persistent instructions to enforce the\
&#x20;   new visual identity and technical requirements\
&#x20;   during subsequent implementation phases.\
\
\==================================================\
17\. COMPLETION INSTRUCTIONS\
\==================================================\
\
Before finishing Phase 2:\
\
\- Verify that every mandatory assessment requirement\
&#x20; is covered by the design.\
\- Verify that the proposed implementation is feasible\
&#x20; using Streamlit and Python.\
\- Verify that the design follows the new attached\
&#x20; reference image's visual direction.\
\- Resolve conflicting instructions from previous\
&#x20; planning documents.\
\- Keep the implementation scope realistic for the\
&#x20; 150-minute assessment.\
\- Clearly distinguish planned features from completed\
&#x20; features.\
\
At the end, provide:\
\
\- Summary of completed design documents\
\- Proposed project structure\
\- Visual design summary\
\- Screen-by-screen overview\
\- Database architecture summary\
\- Tool-calling workflow\
\- Assessment coverage checklist\
\- Any technical limitations\
\- Recommended implementation sequence\
\
Stop after completing Phase 2.\
\
Wait for my instruction before beginning Phase 3.
```

## Phase 3 — Database and backend

```text
Complete Phase 3 of Timetable Desk. Read ASSESSMENT.txt, AGENTS.md,\
and the existing architecture and database design notes. Follow the\
project structure from Phase 2 where practical. Append this exact\
prompt to PROMPTS.md under "Phase 3 — Database and backend".\
\
1\. Create the SQLite backend using Python's built-in sqlite3 module.\
&#x20;  Create timetable.db with the exact assessment tables and fields:\
\
&#x20;  courses\
&#x20;  \- course_id\
&#x20;  \- course_code\
&#x20;  \- course_name\
&#x20;  \- faculty_name\
\
&#x20;  timetable\
&#x20;  \- schedule_id\
&#x20;  \- course_code\
&#x20;  \- day\
&#x20;  \- start_time\
&#x20;  \- end_time\
&#x20;  \- room\
\
&#x20;  Use primary keys, a unique course code, and a foreign key from\
&#x20;  timetable.course_code to courses.course_code. Enable foreign-key\
&#x20;  enforcement on each connection. Use parameterized SQL. Use a\
&#x20;  database path that works regardless of the terminal's directory\
&#x20;  and allow a temporary database path for tests.\
\
2\. Add a repeatable database setup and seed command. Use the fictional\
&#x20;  sample data planned in Phase 2, covering at least 10 timetable\
&#x20;  records, 4 courses, and all 5 working days. Include Python and DBMS,\
&#x20;  a populated Friday, and at least one valid course/day combination\
&#x20;  with no class. Running setup twice must preserve existing records\
&#x20;  and avoid duplicates.\
\
3\. Implement backend operations to list courses, retrieve timetable\
&#x20;  records with optional course and weekday filters, and add a class.\
&#x20;  Return timetable rows in Monday-to-Friday order and then by start\
&#x20;  time. Include the course name and faculty when retrieving records\
&#x20;  for the timetable display.\
\
4\. Validate required input, course codes, weekdays, room, and start\
&#x20;  and end times before saving. Store times consistently as HH:MM.\
&#x20;  Reject duplicate entries. Apply the conflict rule from Phase 2.\
&#x20;  If the design leaves conflicts undefined, document the assumption\
&#x20;  you use and keep it consistent in the code and tests.\
\
5\. Add the planned execution_history table and simple functions to\
&#x20;  save and retrieve history records. Store the timestamp, question,\
&#x20;  tool name, arguments, result, and status. The assistant will call\
&#x20;  these functions in Phase 4.\
\
6\. Run tests using the project's .venv and a temporary database.\
&#x20;  Verify schema creation, seed counts and repeatability, filtered\
&#x20;  lookup, an empty result, successful insertion, rejected invalid\
&#x20;  inputs, duplicate rejection, and history persistence. Confirm that\
&#x20;  rerunning setup preserves a class added after seeding.\
\
7\. Finish by reporting the files changed, the exact Windows PowerShell\
&#x20;  commands for setup and testing, the actual record counts, and the\
&#x20;  test results. Give one exact course/day pair that returns a class\
&#x20;  and one that returns no match so I can reuse them in the demo.\
\
Keep this phase focused on the database and data operations.\
The natural-language assistant comes in Phase 4 and the editorial\
Streamlit interface comes after that.
```

## Phase 4 — Tool-calling assistant

```text
Complete Phase 4 of Timetable Desk. Read ASSESSMENT.txt, AGENTS.md,\
the Phase 2 tool design, and the Phase 3 backend code. Reuse the\
existing schema, seed data, and database operations. Append this\
exact prompt to PROMPTS.md under "Phase 4 — Tool-calling assistant".\
\
1\. Implement and document the tools from the approved design:\
&#x20;  \- get_timetable(course_code, day)\
&#x20;  \- list_courses()\
&#x20;  \- get_next_class(course_code)\
&#x20;  \- get_classes_by_day(day)\
\
&#x20;  Document each tool's purpose, accepted arguments, and return value.\
&#x20;  Keep the tool definitions easy to show during the demo.\
\
2\. Implement a clearly labelled rule-based Mock Mode. Match course\
&#x20;  codes and supported course names or aliases against registered\
&#x20;  courses. Support these question patterns using the actual seed data:\
&#x20;  \- "When is my next Python lecture?"\
&#x20;  \- "Where is the DBMS class?"\
&#x20;  \- "Show my classes on Friday."\
&#x20;  \- "List all available courses."\
\
&#x20;  Use Asia/Kolkata for next-class calculations. Select the earliest\
&#x20;  upcoming start time and handle rollover into the following week.\
&#x20;  Make the current time injectable so tests can verify exact results.\
\
3\. Dispatch tool calls through an explicit allowlist. Validate the call\
&#x20;  and its arguments in Python before executing it, including required\
&#x20;  fields, types, known course codes, and allowed weekdays. Return\
&#x20;  specific feedback for missing information, unsupported requests,\
&#x20;  invalid arguments, and valid lookups with no matches. Keep arbitrary\
&#x20;  code execution out of the dispatch path.\
\
4\. Build answers from the actual returned rows. If a room lookup matches\
&#x20;  several class sessions, show the relevant sessions with their day,\
&#x20;  time, and room so the answer stays unambiguous. Return a structured\
&#x20;  result that the Streamlit UI can later use to display the answer,\
&#x20;  selected tool, arguments, returned records, and status. Save the\
&#x20;  execution through the Phase 3 history functions, including validation\
&#x20;  failures, empty results, and execution errors.\
\
5\. If the instructor-provided endpoint and its API contract are\
&#x20;  available, add the model selector using environment configuration.\
&#x20;  Apply the same validation and allowlist to model-proposed calls.\
&#x20;  Keep the application fully usable in Mock Mode without credentials.\
\
6\. Run the tests in .venv using a temporary seeded database. Cover all\
&#x20;  four example questions, a missing and an unknown course code, an\
&#x20;  invalid weekday, a valid empty result, an unsupported tool, malformed\
&#x20;  arguments, and next-class rollover. Verify the saved history for a\
&#x20;  successful call, a rejected request, and an empty result.\
\
Finish with the files changed, exact test command, and actual test\
results. Include three verified demo inputs with their selected tool,\
arguments, and displayed outcome: one successful lookup, one invalid\
request, and one valid request with no scheduled class.\
\
Stop after verifying the assistant. The Streamlit UI is Phase 5.
```

## Phase 5 — Streamlit UI

```text
Complete Phase 5 of Timetable Desk. Read ASSESSMENT.txt, AGENTS.md,\
the Phase 2 UI and design notes, and the existing Phase 3 and Phase 4\
code. Append this exact prompt to PROMPTS.md under "Phase 5 — Streamlit UI".\
\
Build the five screens in Streamlit using the existing database and\
assistant functions. Keep validation, tool dispatch, and answer\
generation in the Python backend.\
\
1\. Overview\
&#x20;  Create an editorial landing screen with the heading "Your Week",\
&#x20;  today's date in Asia/Kolkata, and the next scheduled class. Include\
&#x20;  clear actions to open the Assistant and Timetable. Use actual\
&#x20;  database records and show a clear empty state when needed.\
\
2\. Assistant\
&#x20;  Provide a question field, a few verified example queries, and a\
&#x20;  visible operating-mode label. Show the grounded answer and an\
&#x20;  expandable Execution Details section with the tool name, arguments,\
&#x20;  returned records, and status. Provide a way to view the tool\
&#x20;  definitions for the assessment screenshot. Make rejected inputs\
&#x20;  and valid queries with zero matches visually distinct.\
\
3\. Timetable\
&#x20;  Show the weekly schedule with weekday and course filters. Display\
&#x20;  class times, course code, course name, faculty, and room. Sort by\
&#x20;  weekday and start time. Show feedback when a filtered view is empty.\
\
4\. Add Class\
&#x20;  Use a Streamlit form with course, weekday, start time, end time,\
&#x20;  and room. Display the backend's validation messages or a save\
&#x20;  confirmation. Verify a saved record appears in the timetable.\
\
5\. History\
&#x20;  Show saved executions newest first. Include the timestamp, question,\
&#x20;  tool, arguments, result, and status. Use expandable details where\
&#x20;  they help keep the screen readable.\
\
Use the attached image as inspiration for an original editorial\
layout. Apply the warm off-white palette, oversized serif headings,\
muted dark green accents, thin dividers, and generous spacing from\
the design notes. Keep navigation and primary actions easy to find.\
Use native Streamlit controls and check that the layout works on a\
laptop and at narrower widths.\
\
Launch the app from the project's .venv and test the main flows in\
the browser. Use the verified Phase 4 queries to check a successful\
lookup, a rejected request, and a valid empty result. Check their\
History entries and verify class insertion through the UI. Run the\
existing automated tests again. Report which checks actually ran,\
the results, any open issues, and the exact PowerShell launch command.[@Template Creator](plugin://template-creator@openai-primary-runtime) 
```

### Launch verification

```text
Launch the Phase 5 Streamlit application using the existing\
virtual environment. Install any missing dependencies, resolve\
startup errors, and provide me with the working localhost URL\
and exact PowerShell command to launch it again.
```

## Phase 6 — Premium 3D UI, Micro-interactions and Motion Design

```text
Complete Phase 6 of Timetable Desk — Premium 3D UI,\
Micro-interactions and Motion Design.\
\
Act as a senior creative frontend developer specialising\
in interactive websites, 3D interfaces and premium UX.\
\
Read the existing frontend implementation, DESIGN_SYSTEM.md,\
UI_DESIGN.md and AGENTS.md.\
\
Append this exact prompt to PROMPTS.md.\
\
I like the application's current visual identity.\
Preserve its warm off-white background, dark green accents,\
editorial typography and minimalist composition.\
\
Enhance the existing application with sophisticated\
3D effects, popping tiles and smooth interactive animations.\
\
\==================================================\
1\. INTERACTIVE 3D CALENDAR\
\==================================================\
\
Upgrade the existing homepage calendar into a visually\
convincing interactive 3D centrepiece.\
\
Implement:\
\
\- Continuous gentle floating animation.\
\- Realistic perspective and depth.\
\- Mouse-responsive 3D rotation.\
\- Smooth cursor-following tilt.\
\- Dynamic soft shadows underneath the calendar.\
\- Subtle lighting changes during movement.\
\- Smooth return to the original position when\
&#x20; the cursor leaves.\
\- Slight enlargement when hovered.\
\- A subtle page-turn effect if technically feasible.\
\
Suggested animation parameters:\
\
\- Floating movement: 6–10px\
\- Floating duration: 5–7 seconds\
\- Maximum horizontal rotation: 10 degrees\
\- Maximum vertical rotation: 8 degrees\
\- Hover scale: 1.06\
\- Perspective: 1000–1200px\
\
Use CSS 3D transforms and lightweight JavaScript\
where appropriate.\
\
If a lightweight genuine 3D calendar can be implemented\
using a self-contained Streamlit component, consider it.\
\
Otherwise use layered visual elements to create\
a convincing dimensional effect.\
\
Ensure the calendar never obscures the "Your Week."\
heading or interferes with nearby controls.\
\
\==================================================\
2\. POPPING STATISTIC TILES\
\==================================================\
\
Transform the four homepage statistics into elegant,\
interactive floating tiles:\
\
\- Today's Classes\
\- Next Lecture\
\- Registered Courses\
\- Weekly Classes\
\
Use the following styling:\
\
\- Warm ivory surfaces\
\- Subtle borders\
\- Soft layered shadows\
\- Refined corner radius\
\- Large editorial numbers\
\- Small uppercase labels\
\- Balanced spacing\
\
Entrance animation:\
\
\- Initial opacity: 0\
\- Initial scale: 0.92\
\- Initial vertical offset: 20px\
\- Final opacity: 1\
\- Final scale: 1\
\- Duration: 450–600ms\
\- Stagger delay: 80–120ms per tile\
\- Smooth spring-like easing\
\
Hover animation:\
\
\- Lift upward by 6–8px\
\- Scale to approximately 1.03\
\- Increase shadow depth\
\- Introduce subtle perspective tilt\
\- Smoothly return on mouse leave\
\
Add animated number counting for numerical statistics\
when first displayed, using actual database values.\
\
Make tiles clickable only where a meaningful navigation\
action exists.\
\
\==================================================\
3\. ZOOM EFFECT ON NAVIGATION\
\==================================================\
\
Upgrade the navigation items:\
\
\- Overview\
\- Assistant\
\- Timetable\
\- Add Class\
\- History\
\
Apply the following interactions:\
\
ON HOVER\
\- Smooth zoom to 1.08–1.12 scale.\
\- Slight dark green colour transition.\
\- Animated underline growing from the centre.\
\- Smooth transition duration of 200–250ms.\
\
ON CLICK\
\- Brief compression to 0.95 scale.\
\- Smooth return to normal size.\
\- Clear active-page indication.\
\
ACTIVE PAGE\
\- Slightly increased font weight.\
\- Persistent dark green underline.\
\- Refined active-state styling.\
\
Ensure transformations do not move neighbouring\
navigation items or cause layout shifts.\
\
\==================================================\
4\. PREMIUM BUTTON ANIMATIONS\
\==================================================\
\
Apply consistent interactive effects to all buttons,\
including:\
\
\- Ask Assistant\
\- View Timetable\
\- Submit Query\
\- Save Class\
\- Reset\
\- Filter controls\
\- Other interactive actions\
\
ON HOVER\
\- Scale to 1.04–1.06.\
\- Lift by 2–3px.\
\- Increase shadow depth.\
\- Smooth background and text colour transition.\
\
ON CLICK\
\- Compress to approximately 0.96 scale.\
\- Return smoothly with subtle spring easing.\
\
Use smooth cubic-bezier transitions.\
\
Maintain accessible keyboard focus states.\
\
\==================================================\
5\. SMOOTH PAGE TRANSITIONS\
\==================================================\
\
Introduce subtle transitions when navigating between\
application pages.\
\
Use:\
\
\- Fade-in effect\
\- Scale from 0.985 to 1\
\- Vertical movement from 10px to 0\
\- Duration of 300–450ms\
\- Smooth easing\
\
Animate meaningful page changes only.\
\
Prevent unnecessary animation replay when Streamlit\
reruns due to form inputs, filters or other interactions.\
\
Prevent flashing, blank screens and layout instability.\
\
\==================================================\
6\. ASSISTANT PAGE\
\==================================================\
\
Enhance the assistant interface with:\
\
\- An elegant floating question input.\
\- Subtle focus animation.\
\- Interactive example question tiles.\
\- Hover zoom on suggested questions.\
\- Smooth answer reveal animation.\
\- Lightweight loading indicator.\
\- Animated expandable execution details.\
\- Refined success, validation and empty-result states.\
\
Ensure the displayed answer continues to come\
from actual backend tool results.\
\
\==================================================\
7\. TIMETABLE PAGE\
\==================================================\
\
Add:\
\
\- Interactive weekday selectors.\
\- Smooth zoom on weekday selection.\
\- Animated active indicators.\
\- Subtle row elevation and highlighting.\
\- Staggered appearance of timetable entries.\
\- Elegant transitions when changing filters.\
\- A refined highlight for the next scheduled class.\
\
Keep the timetable readable and easy to scan.\
\
\==================================================\
8\. ADD CLASS AND HISTORY\
\==================================================\
\
Add Class:\
\
\- Smooth input focus transitions.\
\- Animated dropdown interactions where supported.\
\- Refined save button interaction.\
\- Success confirmation animation.\
\- Gentle validation feedback.\
\
History:\
\
\- Smooth expandable execution records.\
\- Subtle hover elevation.\
\- Animated status indicators where appropriate.\
\- Clean transitions when displaying execution details.\
\
\==================================================\
9\. DATE, TIME AND HOMEPAGE SPACING\
\==================================================\
\
\- Automatically update the displayed IST clock.\
\- Avoid full application refreshes for clock updates.\
\- Verify date and next-class calculations.\
\- Reduce excessive top whitespace slightly.\
\- Improve first-screen visibility of statistics.\
\- Optimise layouts for 1920x1080 and 1366x768.\
\- Maintain responsive behaviour at narrower widths.\
\
\==================================================\
10\. MOTION DESIGN AND PERFORMANCE\
\==================================================\
\
Aim for a premium, smooth and restrained experience.\
\
Prioritise:\
\
\- GPU-friendly transform and opacity animations.\
\- Smooth 60 FPS interactions where possible.\
\- Reusable CSS variables and animation definitions.\
\- Lightweight implementation.\
\- Responsive desktop and mobile layouts.\
\- Reduced-motion accessibility preferences.\
\
Avoid excessive bouncing, flashing, constant unnecessary\
movement and distracting visual effects.\
\
Use native Streamlit components wherever practical.\
\
Use a self-contained custom component for interactive\
3D effects when necessary.\
\
Keep JavaScript scoped to the custom component.\
Avoid fragile modifications to Streamlit's parent DOM.\
\
Preserve all existing Python backend functionality,\
database records, validation logic and tool calling.\
\
\==================================================\
11\. TESTING AND VISUAL VERIFICATION\
\==================================================\
\
Launch the updated application.\
\
Inspect the actual rendered interface in a browser\
where browser automation is available.\
\
Verify:\
\
\- Calendar animation and interaction.\
\- Popping statistic tiles.\
\- Navigation zoom effects.\
\- Button hover and click animations.\
\- Page transitions.\
\- Assistant functionality.\
\- Timetable filters.\
\- Class insertion.\
\- Execution history.\
\- Responsive layouts.\
\- Existing automated tests.\
\
Fix any visual or functional regressions.\
\
Capture screenshots of the updated screens where possible.\
\
Report which animations were implemented, which were\
actually verified, and any Streamlit limitations.\
\
Provide the working localhost URL and exact\
PowerShell launch command.\
\
Stop after completing Phase 6.
```

## Phase 6.5 — Interactive 3D Calendar and Final UI Refinements

```text
Complete Phase 6.5 of Timetable Desk — Interactive 3D Calendar and Final UI Refinements.\
\
Read the current implementation, AGENTS.md, DESIGN_SYSTEM.md, UI_DESIGN.md, and ASSESSMENT.txt. Append this exact prompt once to PROMPTS.md. Inspect the running Overview page, then implement and test the changes in the existing project.\
\
1\. Preserve the approved visual design\
\
Keep the “Your Week.” hero, editorial typography, warm off-white background, forest-green accents, and current page layout. Use the attached mockup as the visual target for the expanded calendar. Omit its visible arrows and Today button.\
\
Keep the calendar compact at rest. Preserve its triangular green stand, spiral binding, cream paper, month and year heading, folded corners, paper thickness, soft shadow, gentle float, and subtle pointer tilt. Generate real, selectable dates for each month.\
\
2\. Build the calendar and integrate GSAP\
\
Use HTML, CSS 3D transforms, and JavaScript in a self-contained bidirectional Streamlit component. Reuse the existing calendar implementation where practical. Bundle GSAP and the plugins used locally so the demo works offline.\
\
Use GSAP Core timelines for page turns, GSAP Observer for intentional wheel gestures, and GSAP ScrollTrigger for scroll-triggered reveals where it can observe the actual scrolling container. Keep component JavaScript scoped to its own DOM. For content outside the component, use a supported CSS or browser fallback where needed.\
\
3\. Implement hover expansion and arrowless controls\
\
\- On hover or keyboard focus, enlarge the calendar by approximately 25% over 450 ms with smooth easing. Deepen its shadow and reduce floating motion while the user interacts. Reserve enough space to keep the “Your Week.” lettering stationary and the calendar unclipped.\
\- Show a brief first-use hint: “Click to engage · Scroll or drag to flip.”\
\- Hover previews the calendar. Clicking its paper or focusing it by keyboard engages it. While engaged, scrolling down advances one month and scrolling up goes back one month. Handle trackpad momentum so one deliberate gesture produces one flip.\
\- Drag the paper upward for the next month or downward for the previous month. Let the animation follow drag progress. A short or cancelled drag should settle back. Suppress date clicks after a drag.\
\- Make the folded bottom-right corner clickable for the next month and the bottom-left corner clickable for the previous month. Give both controls accessible names and visible keyboard focus.\
\- On touchscreens, tap to expand, swipe up or down to flip, tap a date to select it, and tap outside to collapse.\
\- With calendar focus, Right and Left change months, Home returns to today in IST, and Escape disengages and collapses the calendar. Double-clicking the month heading also returns to today.\
\- Restore normal page scrolling when the user disengages or moves outside the calendar. Keep the displayed month when the calendar collapses.\
\
4\. Animate a physical page turn\
\
Keep the stand and spiral binding stationary. Lift the paper from its bottom edge, curl it upward around the top binding, move a soft shadow across the page underneath, then settle on the new month. Reverse the motion when going back.\
\
Use perspective, layered paper, a top-centre transform origin, and backface visibility to keep the dates readable. Aim for a 650–800 ms flip. Handle rapid input without skipped months, overlapping pages, or duplicate events. Honour reduced-motion preferences with an immediate or short transition that preserves every control.\
\
5\. Connect selected dates to the real timetable\
\
\- Initialise to the current date in Asia/Kolkata. Generate correct weekday alignment, leap years, month lengths, and December/January rollover.\
\- Mark today with a solid green circle, the selected date with an outline, and scheduled dates with a small dot. Derive dots from the weekdays represented in SQLite. Keep weekends muted and selectable.\
\- Flip months locally. When a date is selected, send its ISO date to Python, validate it, derive the weekday, and query the existing backend for that recurring weekly schedule.\
\- Beneath the hero, show the selected date and its classes in chronological order, including course code, course name, faculty, room, start time, and end time. Label this as the recurring weekly schedule. Display a clear empty state for a day with zero classes.\
\- Add a “Back to next class” action to restore the default overview.\
\- Preserve the displayed month and selected date across Streamlit reruns. Clock updates must not reset the calendar. After saving a class, refresh the relevant indicators, selected-day schedule, and statistics. Keep timetable storage based on recurring weekdays.\
\
6\. Refine statistics, scrolling, buttons, and navigation\
\
\- Replace the redundant Next Lecture tile with Weekly Lecture Hours. Keep the four tiles ordered as Today’s Classes, Weekly Lecture Hours, Registered Courses, and Weekly Classes.\
\- Calculate weekly lecture duration from the actual SQLite start and end times. Sum minutes before formatting so 45-minute and 90-minute classes are counted accurately.\
\- Preserve the popping tile effect. Use subtle staggered reveals as tiles enter view, a small hover lift, and number animations that settle on the actual values. Keep text visible if animation assets fail.\
\- Retain the navigation zoom and underline. Use roughly 1.08× scale on navigation hover, 1.05× on button hover, and 0.96× on press. Keep neighbouring elements stationary and keyboard focus visible.\
\- Slightly improve navigation text readability. Add an original dark green desk-calendar favicon. Give the clock control an accessible name and a tooltip that switches between “Pause clock” and “Resume clock”. Keep the IST clock updating independently of the app.\
\- Clean up GSAP observers, timelines, and event listeners on component teardown. Prevent repeated entrance animations on routine Streamlit reruns.\
\
7\. Verify the implementation\
\
Run the existing automated tests in the project’s .venv. Use a temporary seeded database for tests that write records. Launch the app and verify these behaviours in a browser where available:\
\
\- Hover expansion, wheel and trackpad behaviour, drag, corner clicks, touch gestures, keyboard controls, return to today, and normal scrolling outside the calendar.\
\- Rapid inputs, reduced motion, leap-year February, December/January rollover, and today’s IST highlight.\
\- Select a weekday with classes and compare the displayed rows with SQLite. Select a weekend or empty day and confirm the empty state.\
\- Add a class and verify its weekday indicator, selected-day schedule, weekly class count, and lecture-hour total. Check at least one partial-hour duration.\
\- Confirm the selected date survives a Streamlit rerun and a clock update.\
\- Check the hero and controls at 1920×1080, 1366×768, and phone width. Ensure dates remain easy to tap and the enlarged calendar stays inside the viewport.\
\- Run one valid assistant query and verify its execution-history entry.\
\
8\. Report completion\
\
Summarise the files changed and dependencies added. Explain briefly how the GSAP flip works and trace one selected date from the calendar component through Python to SQLite and back to the screen.\
\
Report the actual test results, gestures verified, and any checks still requiring a physical mouse, trackpad, or phone. Provide the working localhost URL and exact Windows PowerShell launch command. Stop after Phase 6.5.
```

## Overview polish request

```text
My call: **improve subtitle legibility, clarify the tile actions, and add the small spacing adjustment. Then start Phase 7.**
```

## Overview polish revision

```text
Make a final polish pass on the Overview page. Check it at 100% browser zoom.\
\
1\. If “COURSE TIMETABLE ASSISTANT” is hard to read, slightly increase its contrast or font size.\
2\. On clickable statistics tiles, replace the lone ↗ with a short label matching the actual destination, such as “View timetable →”. Make the label visible on keyboard focus and discoverable on touchscreens. Keep informational tiles plain.\
3\. Add about 8 px of space above “NEXT CLASS” if it still feels crowded beneath the calendar.\
\
Record this prompt in PROMPTS.md and verify that each clickable tile opens its intended destination.
```

## Phase 7 — Testing and Debugging

```text
Complete Phase 7 of Timetable Desk — Testing and Debugging.\
\
Read ASSESSMENT.txt, AGENTS.md, the existing tests, and any test plan already in the project. Append this exact prompt once to PROMPTS.md. Keep the approved UI design and fix issues found during testing.\
\
1\. Establish a baseline\
Run the existing test suite using the project’s .venv. Record the command and results. Use a temporary copy or a fresh seeded database for checks that add classes or write history. Preserve my working timetable and history. Verify that setup can run twice without duplicating seed records and that all five weekdays are represented.\
\
2\. Test the four assessment cases end to end\
Use actual course codes and rows from the seed data. For each case, record the question, expected outcome, observed outcome, and history entry.\
\
\- Valid course lookup: verify the returned day, time, and room against SQLite.\
\- Missing course code: ask a course-specific question without naming the course. Verify the assistant requests the missing information.\
\- Invalid day: verify Python rejects the argument before the timetable function executes.\
\- Valid course and weekday with no scheduled class: verify the lookup runs successfully and displays an empty result.\
\
Also test “Show my classes on Friday”, “List all available courses”, and “When is my next Python lecture?”. Use a fixed Asia/Kolkata time to verify next-class rollover after the final Friday class. Confirm mock mode works without credentials and clearly displays its mode.\
\
3\. Verify one complete user journey\
In the temporary database, add a fictional class through Add Class. Find it in Timetable, select its weekday on the calendar, then ask the Assistant about it. Check that all three views agree on the course, time, and room. Open History and verify the tool name, arguments, result, and status. Try saving a duplicate and an invalid time range, and confirm the stored records remain correct.\
\
4\. Check the calendar and UI\
Launch the app and exercise all five pages. Verify month flipping, December/January rollover, leap-year February, date selection, weekend empty states, and return to today. Check that ordinary page scrolling works after leaving the calendar. Verify the weekly lecture-hours tile with a 45-minute class. Check keyboard navigation and obvious clipping at 100% browser zoom on a laptop-sized viewport.\
\
5\. Fix, rerun, and report\
Reproduce each failure before changing code. Add a focused regression test where useful, fix the cause, and rerun the affected checks and the full suite. Record actual results in the existing test plan or a concise TEST_RESULTS.md. Distinguish automated checks, browser-verified checks, and anything that still needs manual verification.\
\
Finish with the exact Windows PowerShell commands for running the tests and launching the app, the final pass/fail counts, any outstanding issues, and three verified demo questions covering success, validation failure, and an empty result. Stop after Phase 7.
```

## Phase 8 — Documentation and Screenshot Evidence

```text
Complete Phase 8 of Timetable Desk — Documentation and Screenshot Evidence.\
\
Read ASSESSMENT.txt, AGENTS.md, the current implementation, PROMPTS.md,\
and the actual Phase 7 test results. Append this prompt once to PROMPTS.md.\
\
1\. Prepare README.md for an evaluator running the project on Windows.\
&#x20;  Include the supported Python version and exact PowerShell commands\
&#x20;  to create .venv, install requirements.txt, seed timetable.db, launch\
&#x20;  Streamlit, and run the tests. Verify the commands in a clean temporary\
&#x20;  setup. Explain how to run labelled Mock Mode without credentials.\
&#x20;  Document model configuration only to the extent actually implemented.\
\
2\. Capture real screenshots from the running app using fictional data.\
&#x20;  Save them in docs/screenshots/ with descriptive filenames. Cover:\
&#x20;  \- Overview with the application running and its mode visible.\
&#x20;  \- Populated Timetable with course codes, weekdays, times, and rooms.\
&#x20;  \- Documented tool definitions showing purpose and parameters.\
&#x20;  \- A successful Assistant query with its question, answer, and expanded\
&#x20;    Execution Details showing the tool, arguments, and returned record.\
&#x20;  \- Invalid arguments rejected with a clear validation message.\
&#x20;  \- A valid lookup with no scheduled class.\
&#x20;  \- Execution History showing the corresponding runs.\
\
&#x20;  Use the same successful query in the Assistant and History screenshots\
&#x20;  so the evaluator can follow one request end to end. Frame captures\
&#x20;  around the application and keep text readable. If a capture cannot\
&#x20;  be taken, identify the exact screen and action still needed.\
\
3\. Create PROJECT_REPORT.md covering all nine assessment headings:\
&#x20;  Problem Statement, Features Implemented, Application Architecture\
&#x20;  and Workflow, Database Design, Screenshots, Prompts Used, Testing\
&#x20;  Performed, Limitations and Improvements, and Learning Outcomes.\
\
&#x20;  Trace one verified question from user input through tool selection,\
&#x20;  Python validation, SQLite retrieval, answer generation, and history.\
&#x20;  Embed the screenshots with short captions explaining what each proves.\
&#x20;  Use actual prompts and observed test outcomes. Under Learning Outcomes,\
&#x20;  give me three short reflection questions to answer in my own words.\
\
4\. Verify requirements.txt, the seed data or setup script, screenshot\
&#x20;  paths, and Markdown links. Check the documentation against the current\
&#x20;  code and the marking rubric. Report the files created, commands tested,\
&#x20;  screenshots captured, and anything I still need to complete.\
\
Stop after Phase 8. GitHub publication and the 10-minute silent demo\
with its timestamped voice-over script are later phases.
```

## Phase 9 - Official Skill Lab Project Report Generation

Complete Phase 9 of Timetable Desk — Official Skill Lab\
Project Report Generation.\
\
Act as a professional academic technical writer and\
document formatting specialist.\
\
Read and analyse the following:\
\
\- Skill_Lab_Project_Report_Format.docx\
\- ASSESSMENT.txt\
\- PROJECT_REPORT.md\
\- README.md\
\- PROMPTS.md\
\- AGENTS.md\
\- Existing source code\
\- Database implementation\
\- Actual test results\
\- Existing application screenshots\
\- Relevant architecture and design documentation\
\
Append this exact prompt once to PROMPTS.md.\
\
The supplied Word document is the official institutional\
project report template.\
\
Its formatting and structure take priority over previous\
report design instructions.\
\
Generate the actual completed DOCX and PDF documents.\
\
\==================================================\
1\. OFFICIAL TEMPLATE PRESERVATION\
\==================================================\
\
Create a working copy of the supplied official template.\
\
Preserve:\
\
\- Institutional logos\
\- Institute name\
\- Department name\
\- University affiliation\
\- Official cover page structure\
\- Evaluation report structure\
\- Signature fields\
\- Existing margins\
\- Official heading structure\
\- Table of contents format\
\
Populate the existing template using suitable document\
automation tools.\
\
Preserve the original template file.\
\
Remove instructional paragraphs and placeholder text\
after replacing them with actual report content.\
\
\==================================================\
2\. COVER PAGE\
\==================================================\
\
Populate the following details exactly.\
\
Institution:\
Ramaiah Institute of Technology, Bangalore\
\
Department:\
Computer Science & Engineering\
\
Project Title:\
Timetable Desk — Course Timetable Tool-Calling Assistant\
\
Course Name:\
Skill Lab -II\
\
Course Code:\
25CSSL2\
\
Team Member 1:\
Name: Garvit Rathod\
USN: 1MS25CS059\
\
Team Member 2:\
Name: Alok Kumar\
USN: 1MS25CS009\
\
Month and Year:\
December 2026\
\
This is a two-member group project.\
\
Remove unused student placeholder rows from the cover\
page where appropriate while preserving its layout.\
\
Use professional academic language throughout the report.\
\
Use first-person plural (we, our) where appropriate.\
\
Provide equal attribution to both team members.\
\
Do not invent individual contributions.\
\
\==================================================\
3\. EVALUATION REPORT\
\==================================================\
\
Preserve the original evaluation report page.\
\
Populate the project title and both team members'\
names and USNs in the correct columns.\
\
Leave unused student rows blank.\
\
Preserve the following evaluation components:\
\
\- Project Report\
\- Presentation\
\- Demo Video / Demonstration\
\- Total\
\
Leave the following fields blank for faculty evaluation:\
\
\- Maximum marks\
\- Marks obtained\
\- Total marks\
\- Student signatures\
\- Faculty signature\
\- Head of Department signature\
\
Maintain the original evaluation table formatting.\
\
\==================================================\
4\. TABLE OF CONTENTS\
\==================================================\
\
Preserve the official table of contents format.\
\
Include all ten mandatory sections in their original\
sequence.\
\
Populate accurate page numbers after completing document\
layout and pagination.\
\
Verify the page numbers against the exported PDF.\
\
\==================================================\
5\. REPORT CONTENT\
\==================================================\
\
Follow the exact ten-section structure provided in\
the official institutional template.\
\
\--------------------------------------------------\
SECTION 1 — INTRODUCTION AND PROBLEM STATEMENT\
\--------------------------------------------------\
\
Explain:\
\
\- Background of academic timetable management\
\- Difficulties students face while locating classes\
\- Limitations of conventional timetable systems\
\- Risk of fabricated timetable information\
\- Need for database-grounded responses\
\- Importance of tool-calling assistants\
\- Intended users\
\- Scope of the application\
\
Describe the assigned problem statement accurately\
using ASSESSMENT.txt.\
\
\--------------------------------------------------\
SECTION 2 — OBJECTIVES AND EXPECTED OUTCOMES\
\--------------------------------------------------\
\
Explain the project's objectives, including:\
\
\- Developing an interactive timetable assistant\
\- Supporting natural-language queries\
\- Maintaining structured timetable records\
\- Implementing validated Python tool execution\
\- Generating database-grounded answers\
\- Maintaining execution history\
\- Providing an intuitive user interface\
\- Supporting operation without external API credentials\
\- Handling invalid inputs and empty results\
\
Describe expected outcomes clearly and concisely.\
\
\--------------------------------------------------\
SECTION 3 — TOOLS AND TECHNOLOGIES USED\
\--------------------------------------------------\
\
Create a professionally formatted table containing:\
\
\- Technology\
\- Purpose\
\- Application in this project\
\
Include technologies actually used, such as:\
\
\- Python\
\- Streamlit\
\- SQLite\
\- HTML\
\- CSS\
\- JavaScript\
\- GSAP\
\- Visual Studio Code\
\- OpenAI Codex\
\- Git\
\- Python virtual environment\
\- Testing frameworks\
\
Mention GitHub according to its actual publication status.\
\
Verify every technology against the implementation.\
\
Include dependency versions where relevant and verified.\
\
\--------------------------------------------------\
SECTION 4 — PROPOSED SOLUTION / APPROACH\
\--------------------------------------------------\
\
Explain the overall architecture of Timetable Desk.\
\
Describe the major components:\
\
\- Presentation layer\
\- Natural-language query processing\
\- Tool selection\
\- Argument validation\
\- Tool execution\
\- Database operations\
\- Response generation\
\- Execution history\
\- Interactive calendar component\
\
Create a professional system architecture diagram\
based on the actual implementation.\
\
Include the request-processing workflow:\
\
Student question\
→ Tool selection\
→ Argument extraction\
→ Python validation\
→ Approved tool execution\
→ SQLite retrieval\
→ Grounded answer generation\
→ Execution history\
→ User interface response\
\
Include appropriate validation and error branches.\
\
DATABASE DESIGN\
\
Describe the actual timetable.db database.\
\
Explain the implemented tables, including:\
\
1\. courses\
2\. timetable\
3\. execution_history or its actual implemented equivalent\
\
Include:\
\
\- Column names\
\- Data types\
\- Primary keys\
\- Foreign keys\
\- Relationships\
\- Constraints\
\
Create a compact and technically accurate ER diagram.\
\
Use the actual schema and relationships from the code.\
\
Do not invent database relationships.\
\
Ensure all diagrams remain readable when printed\
on an A4 page.\
\
\--------------------------------------------------\
SECTION 5 — IMPLEMENTATION STEPS\
\--------------------------------------------------\
\
Explain the implementation in a logical sequence.\
\
Include:\
\
5.1 Development environment setup\
\
5.2 Python virtual environment creation\
\
5.3 Database creation and sample data insertion\
\
5.4 Python tool definitions\
\
5.5 Natural-language query processing\
\
5.6 Tool selection and argument validation\
\
5.7 Database retrieval and response generation\
\
5.8 Streamlit frontend implementation\
\
5.9 Interactive 3D calendar and GSAP integration\
\
5.10 Execution history management\
\
5.11 Testing and debugging\
\
5.12 AI-assisted software development\
\
Document actual implemented tool functions such as:\
\
\- get_timetable()\
\- list_courses()\
\- get_next_class()\
\- get_classes_by_day()\
\
Verify their exact names, parameters and return values\
against the source code.\
\
Include a compact table explaining each tool's purpose,\
parameters and output.\
\
Explain how arbitrary code execution is prevented.\
\
Explain parameterised SQL queries and input validation.\
\
Explain the implemented Mock Mode accurately.\
\
Clearly distinguish rule-based tool selection from\
external LLM integration.\
\
Describe only implemented capabilities as completed\
features.\
\
PROMPT ENGINEERING\
\
The assessment allocates 25 marks to prompt engineering.\
\
Give this topic appropriate coverage.\
\
Include representative actual prompts from PROMPTS.md\
covering:\
\
\- Requirement analysis\
\- Role definition\
\- System and workflow design\
\- Database schema design\
\- Code generation\
\- Frontend implementation\
\- Debugging\
\- Testing\
\- UI improvement\
\
Explain the purpose and outcome of each selected prompt.\
\
Use genuine prompt excerpts and clearly identify them\
as excerpts.\
\
Reference PROMPTS.md for complete prompt history.\
\
\--------------------------------------------------\
SECTION 6 — SCREENSHOTS OF IMPLEMENTATION\
\--------------------------------------------------\
\
Inspect all existing screenshots.\
\
Embed genuine screenshots of the actual application.\
\
Include the following evidence wherever available:\
\
Figure 1: Application homepage\
\
Figure 2: Interactive calendar and date selection\
\
Figure 3: Populated weekly timetable\
\
Figure 4: Add Class functionality\
\
Figure 5: Python tool definitions and parameters\
\
Figure 6: Successful natural-language query\
\
Figure 7: Tool execution details and returned data\
\
Figure 8: Invalid argument rejection\
\
Figure 9: Valid query with no matching schedule\
\
Figure 10: Execution history\
\
Adjust figure numbering to account for preceding\
architecture and database diagrams.\
\
Ensure the five mandatory screenshot evidence categories\
from ASSESSMENT.txt are covered.\
\
For missing screenshots, launch the application and\
capture genuine evidence using browser automation\
where available.\
\
Use temporary fictional data for demonstrations that\
modify the database.\
\
Maintain:\
\
\- Original image aspect ratios\
\- Readable text\
\- Consistent widths\
\- Appropriate alignment\
\- Numbered figure captions\
\- Brief technical explanations\
\- Clean page breaks\
\
Crop unnecessary browser tabs and unrelated desktop\
areas where appropriate.\
\
Avoid blurry, stretched or excessively compressed images.\
\
Never fabricate application screenshots.\
\
\--------------------------------------------------\
SECTION 7 — RESULTS AND OUTPUTS\
\--------------------------------------------------\
\
Use actual Phase 7 test results and observed application\
outputs.\
\
Create a professional test case table containing:\
\
\- Test ID\
\- Test scenario\
\- Input\
\- Expected result\
\- Actual result\
\- Status\
\
Include mandatory assessment cases:\
\
1\. Valid course lookup\
2\. Missing course code\
3\. Invalid weekday\
4\. Valid query with no scheduled class\
\
Also include verified additional cases such as:\
\
\- Unknown course code\
\- Listing available courses\
\- Friday timetable retrieval\
\- Next lecture lookup\
\- Duplicate class rejection\
\- Invalid time range\
\- Successful class insertion\
\- Execution history verification\
\- Calendar date selection\
\- Weekly lecture hour calculation\
\
Include actual automated test counts and results.\
\
Rerun relevant tests if necessary.\
\
Explain whether each major project objective was\
achieved based on evidence.\
\
Never claim a test passed unless it was actually\
verified.\
\
\--------------------------------------------------\
SECTION 8 — CHALLENGES FACED AND SOLUTIONS\
\--------------------------------------------------\
\
Document genuine technical challenges encountered\
during development.\
\
Consider the following where supported by project\
history:\
\
\- Python module import errors\
\- Database initialisation\
\- Duplicate timetable records\
\- Natural-language query interpretation\
\- Input validation\
\- Streamlit reruns\
\- Maintaining application state\
\- Interactive calendar integration\
\- Animation and interaction handling\
\- Responsive layout issues\
\
Use a table containing:\
\
\- Challenge\
\- Cause\
\- Solution\
\- Outcome\
\
Include a subsection covering limitations and future\
improvements.\
\
Potential future improvements may include:\
\
\- Advanced natural-language understanding\
\- Instructor-provided LLM integration\
\- Student authentication\
\- Personalised timetables\
\- Academic holiday support\
\- Notifications and reminders\
\- Calendar export functionality\
\
Clearly identify future enhancements.\
\
\--------------------------------------------------\
SECTION 9 — CONCLUSION AND KEY TAKEAWAYS\
\--------------------------------------------------\
\
Summarise:\
\
\- The problem addressed\
\- The implemented solution\
\- Major features\
\- Verified results\
\- Benefits of grounded tool execution\
\- Importance of validation\
\- AI-assisted software development\
\- Database integration\
\- Frontend and backend communication\
\- Testing and debugging practices\
\
Include a Learning Outcomes subsection covering\
technical concepts demonstrated during the project.\
\
Draft learning outcomes for both students to review\
and personalise before submission.\
\
Avoid unsupported claims about personal experiences.\
\
\--------------------------------------------------\
SECTION 10 — REFERENCES\
\--------------------------------------------------\
\
Include genuine references actually used during\
development.\
\
Potential references include:\
\
\- Python official documentation\
\- Streamlit official documentation\
\- SQLite official documentation\
\- GSAP official documentation\
\- Git documentation\
\- OpenAI Codex documentation\
\- Supplied assessment document\
\
Verify titles and URLs.\
\
Use consistent numbered reference formatting.\
\
Never fabricate sources, publications or citations.\
\
\==================================================\
6\. MANDATORY FORMATTING\
\==================================================\
\
Strictly follow the official institutional template.\
\
\- Paper size: A4\
\- Font: Times New Roman\
\- Body text: 12 pt\
\- Main headings: 14 pt, bold\
\- Subheadings: 12 pt, bold\
\- Line spacing: 1.5\
\- Body alignment: Justified\
\- Page numbers throughout\
\- Numbered figures\
\- Numbered tables\
\- Descriptive captions\
\- Consistent margins\
\- Proper paragraph spacing\
\- Professional academic writing\
\
Suggested report length: 8–12 pages.\
\
Target the suggested length through concise writing,\
combined figures and efficient layout.\
\
Prioritise readable evidence and mandatory content\
if extra pages are necessary.\
\
Avoid unnecessary filler, decorative graphics,\
excessive whitespace and repeated explanations.\
\
Preserve the original formatting of official\
institutional pages.\
\
\==================================================\
7\. ASSESSMENT COMPLIANCE\
\==================================================\
\
Verify that all nine mandatory documentation\
requirements from ASSESSMENT.txt are included:\
\
1\. Problem Statement\
2\. Features Implemented\
3\. Application Architecture / Workflow\
4\. Database Design\
5\. Screenshots\
6\. Prompts Used\
7\. Testing Performed\
8\. Limitations and Improvements\
9\. Learning Outcomes\
\
Verify that all ten official template sections\
are present in their original order.\
\
Ensure the report accurately reflects the actual\
application implementation.\
\
\==================================================\
8\. OUTPUT FILES\
\==================================================\
\
Create the following files:\
\
submission/Timetable_Desk_Project_Report.docx\
\
submission/Timetable_Desk_Project_Report.pdf\
\
Use python-docx, Microsoft Word automation or other\
suitable document-generation tools.\
\
Use Microsoft Word or LibreOffice to export the PDF\
where available.\
\
Install necessary document-generation dependencies\
in an isolated environment when required.\
\
Keep report-generation dependencies separate from\
the application's runtime dependencies.\
\
Generate both actual documents.\
\
\==================================================\
9\. FINAL QUALITY VERIFICATION\
\==================================================\
\
Render and visually inspect every page of the report.\
\
Verify:\
\
\- Correct institutional logos\
\- Correct student names and USNs\
\- Correct course name and code\
\- Accurate project title\
\- Correct evaluation report formatting\
\- Correct table of contents page numbers\
\- Consistent fonts and line spacing\
\- Properly aligned tables\
\- Readable screenshots\
\- Correct figure numbering\
\- Accurate diagrams\
\- No cropped content\
\- No overlapping elements\
\- No unnecessary blank pages\
\- No unresolved instructional placeholders\
\- No fabricated technical claims\
\
Fix formatting problems before completion.\
\
Provide a final summary containing:\
\
\- Generated file locations\
\- Total page count\
\- Sections completed\
\- Screenshots included\
\- Assessment coverage\
\- Any remaining issues\
\- Items requiring personal review\
\
Preserve the completed application and its functionality.\
\
Stop after completing Phase 9.

## Phase 10 - Skill Lab presentation

Complete Phase 10 of Timetable Desk. Design an original PowerPoint template based on our actual website UI, then use it to create the finished Skill Lab presentation and a matching PDF.\
\
Read the completed project report, ASSESSMENT.txt, DESIGN_SYSTEM.md, UI_DESIGN.md, the current frontend theme, verified test results, PROMPTS.md, and actual application screenshots. Inspect the Overview page or its latest screenshot before designing the deck. Append this prompt once to PROMPTS.md.\
\
DELIVERABLES\
\
Create these files:\
\- submission/Timetable_Desk_Presentation.pptx — completed editable deck\
\- submission/Timetable_Desk_Presentation.pdf — matching presentation PDF\
\- submission/Timetable_Desk_Template.potx — reusable PowerPoint template\
\
Create the POTX in the proper PowerPoint template format. Verify that opening it creates a new presentation using the Timetable Desk theme. If the installed tools cannot export a valid POTX, supply a reusable template PPTX and explain that limitation.\
\
1\. BUILD THE VISUAL TEMPLATE\
\
Use a 16:9 canvas. Sample the actual colours and typography from the website. Match the warm off-white background, near-black editorial headings, forest-green accents, fine rules, and understated typography used for course codes and timestamps.\
\
Give the presentation a recognisable visual rhythm:\
\- Cover: an oversized “Timetable Desk” title paired with the original green desk-calendar asset from the project. Place the subtitle and team details beneath it. Use “Timetable Desk” as selectable PowerPoint text.\
\- Content slides: a small upper-left section label, a clear headline, generous margins, and one dominant visual or argument.\
\- Evidence slides: let the screenshot occupy most of the canvas. Crop to the relevant UI and use up to two numbered callouts to guide the evaluator.\
\- Closing slide: return to the cover typography and green calendar motif.\
\
Create reusable master layouts for a cover, text with image, screenshot with callouts, architecture diagram, comparison or results table, and closing slide. Use theme colours, theme fonts, and editable placeholders. Keep diagrams, labels, tables, and headings editable. Choose installed font fallbacks that render correctly in both PowerPoint and PDF.\
\
Aim for 32–44 pt slide titles and 20–24 pt body text. Adjust layouts when content feels crowded. Omit browser tabs, desktop chrome, decorative badges, and fake navigation controls. The slides should also work as a static PDF.\
\
2\. TELL THE PROJECT STORY IN APPROXIMATELY 10 SLIDES\
\
Slide 1 — Timetable Desk\
Subtitle: Course Timetable Tool-Calling Assistant\
Garvit Rathod — 1MS25CS059\
Alok Kumar — 1MS25CS009\
Skill Lab -II | 25CSSL2\
Department of Computer Science & Engineering\
Ramaiah Institute of Technology, Bangalore | December 2026\
\
Slide 2 — “Where is my Python class on Monday?”\
Open with this student question if it matches a verified test case. Explain what makes an answer trustworthy: the course, time, and room must come from the timetable. Carry the same question through the presentation.\
\
Slide 3 — The student experience\
Use a real screenshot to show the timetable and how a student reaches the Assistant. Briefly show how Add Class keeps the schedule current. Give the interactive calendar one clear callout.\
\
Slide 4 — How a question becomes a tool call\
Draw an editable architecture diagram based on the implementation. Show tool selection, argument validation, approved Python function, SQLite retrieval, answer formatting, and execution history. Identify the operating mode used in the demonstration.\
\
Slide 5 — Where the timetable lives\
Use an editable schema diagram showing the actual tables, keys, and relationships. Include the verified timetable row that supports the opening question. Check names and values against the project.\
\
Slide 6 — One answer, traced end to end\
Make this the strongest technical slide. Use a large crop of the real Assistant result with Execution Details expanded. Connect the question, selected tool, validated arguments, database row, and displayed answer. Split this into two slides if the screenshot would otherwise be unreadable.\
\
Slide 7 — What happens when a query fails?\
Show the difference between missing input, an invalid weekday, and a valid lookup that returns zero classes. Include a readable crop of a corresponding History entry. Use actual project examples.\
\
Slide 8 — How we used AI during development\
Use two or three brief, genuine prompt excerpts from PROMPTS.md. Pair each with a concrete outcome. Include one debugging example supported by the project history.\
\
Slide 9 — What we tested\
Show the four mandatory assessment cases with concise inputs and observed outcomes. Include the automated test count only if verified. A readable results table is sufficient.\
\
Slide 10 — Outcome and key takeaways\
Return to the opening question. Summarise what the team demonstrated, one documented limitation, and one realistic improvement. Use the project report for team learning outcomes.\
\
3\. PREPARE FOR THE ACTUAL PRESENTATION\
\
Write short speaker notes for each slide. Explain what to point at, why it matters, and how to transition to the next slide. Keep notes specific to the implementation. Use verified screenshots, prompts, tool names, and test results throughout.\
\
4\. VERIFY THE OUTPUT\
\
Open the completed deck and export it to PDF. Render and visually inspect every slide. Check text overflow, missing fonts or assets, diagram alignment, screenshot readability, and names and USNs. Confirm that the deck and PDF have the same slide count.\
\
Pay particular attention to slide 6: the evaluator should be able to read the tool arguments and resulting room and time in full-screen presentation mode.\
\
Provide the three final file paths, slide count, and any export or rendering issues. Stop after Phase 10.

## Phase 11 - GitHub submission preparation

Complete Phase 11 of Timetable Desk — GitHub submission preparation.\
\
1\. Read ASSESSMENT.txt and README.md. Append this prompt once to PROMPTS.md.\
&#x20;  Inspect the current Git branch, commit history, remotes, and working tree.\
&#x20;  Reuse the existing repository and preserve its history.\
\
2\. Review what the evaluator will receive. Include the application source,\
&#x20;  requirements.txt, seed/setup script, tests, local calendar and GSAP assets,\
&#x20;  README, prompt history, and screenshot evidence. Check that README links\
&#x20;  open the correct files. Keep .venv, caches, credentials, .env files,\
&#x20;  and local execution history out of Git. Verify the seed script can\
&#x20;  recreate timetable.db with fictional data.\
\
3\. Review the intended files and create a local commit if there are changes.\
&#x20;  Clone that commit into a temporary directory. Follow the documented\
&#x20;  Windows setup steps there: create the virtual environment, install\
&#x20;  dependencies, initialise the database, launch Streamlit in Mock Mode,\
&#x20;  run one verified timetable query, and run the automated tests.\
&#x20;  Fix any reproducibility issues and verify the final commit again.\
\
4\. Report the verified commit hash, branch, test results, and any steps\
&#x20;  that could not be checked. Inspect the existing origin and give me the\
&#x20;  exact PowerShell command to publish the verified branch. If origin is\
&#x20;  missing, tell me where to enter my GitHub repository URL. Stop before\
&#x20;  pushing so I can confirm the destination and visibility.
