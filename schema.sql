CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY,
    course_code TEXT NOT NULL UNIQUE
        CHECK (course_code <> '' AND course_code = upper(trim(course_code))),
    course_name TEXT NOT NULL CHECK (trim(course_name) <> ''),
    faculty_name TEXT NOT NULL CHECK (trim(faculty_name) <> '')
);

CREATE TABLE IF NOT EXISTS timetable (
    schedule_id INTEGER PRIMARY KEY,
    course_code TEXT NOT NULL REFERENCES courses(course_code)
        ON UPDATE RESTRICT ON DELETE RESTRICT,
    day TEXT NOT NULL CHECK (day IN ('Monday','Tuesday','Wednesday','Thursday','Friday')),
    start_time TEXT NOT NULL CHECK (
        start_time GLOB '[0-2][0-9]:[0-5][0-9]' AND start_time < '24:00'
    ),
    end_time TEXT NOT NULL CHECK (
        end_time GLOB '[0-2][0-9]:[0-5][0-9]' AND end_time < '24:00'
    ),
    room TEXT NOT NULL CHECK (room <> '' AND room = upper(trim(room))),
    CHECK (start_time < end_time),
    UNIQUE (course_code, day, start_time, end_time, room)
);

CREATE TABLE IF NOT EXISTS execution_history (
    execution_id INTEGER PRIMARY KEY,
    timestamp TEXT NOT NULL,
    user_question TEXT NOT NULL,
    tool_name TEXT NOT NULL CHECK (trim(tool_name) <> ''),
    arguments TEXT NOT NULL,
    result TEXT NOT NULL,
    status TEXT NOT NULL CHECK (
        status IN ('success', 'validation_failure', 'empty', 'execution_error')
    ),
    mode TEXT NOT NULL CHECK (mode IN ('Mock Mode', 'Model Connected'))
);
