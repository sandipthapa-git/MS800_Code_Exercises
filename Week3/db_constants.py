DB_NAME = 'students.db'

CREATE_TABLE_QUERY = """
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    address TEXT NOT NULL,
    age INTEGER NOT NULL
);
"""

ADD_STUDENT_QUERY = """
INSERT INTO students (name, address, age) VALUES (?, ?, ?)
"""

UPDATE_STUDENT_QUERY = """
UPDATE students SET address = ?, age = ? WHERE id = ?
"""

DELETE_STUDENT_QUERY = """
DELETE FROM students WHERE id = ?
"""

GET_STUDENT_BY_NAME_QUERY = """
SELECT * FROM students WHERE name = ?
"""
