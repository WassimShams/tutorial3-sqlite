import sqlite3

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON;")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE student (
    student_id INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    age        INTEGER
)
""")

cursor.execute("""
CREATE TABLE registered_courses (
    student_id INTEGER NOT NULL,
    course_id  INTEGER NOT NULL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")

cursor.execute("""
CREATE TABLE grades (
    student_id INTEGER NOT NULL,
    course_id  INTEGER NOT NULL,
    grade      REAL NOT NULL CHECK(grade >= 0 AND grade <= 4),
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (student_id, course_id)
        REFERENCES registered_courses(student_id, course_id)
)
""")

cursor.executemany(
    "INSERT INTO student (student_id, name, age) VALUES (?, ?, ?)",
    [
        (1, "Alice", 20),
        (2, "Bob", 22),
        (3, "Charlie", 21),
    ],
)

registrations = [
    (1, 230),
    (2, 230), (2, 350), (2, 311),
    (3, 350), (3, 311), (3, 340),
]
cursor.executemany(
    "INSERT INTO registered_courses (student_id, course_id) VALUES (?, ?)",
    registrations,
)

grades = [
    (1, 230, 3.50),  
    (2, 230, 3.80),  
    (2, 350, 2.60),
    (2, 311, 1.90),
    (3, 350, 2.75),  
    (3, 311, 3.10),
    (3, 340, 1.40),
]
cursor.executemany(
    "INSERT INTO grades (student_id, course_id, grade) VALUES (?, ?, ?)",
    grades,
)

db.commit()


cursor.execute("""
SELECT
    g.student_id,
    g.course_id,
    g.grade AS max_grade
FROM grades g
WHERE g.grade = (
    SELECT MAX(g2.grade)
    FROM grades g2
    WHERE g2.student_id = g.student_id
)
ORDER BY g.student_id, g.course_id
""")
print("Q1) Max grade per student (student_id, course_id, max_grade):")
for row in cursor.fetchall():
    print(row)

cursor.execute("""
SELECT
    student_id,
    ROUND(AVG(grade), 2) AS avg_grade
FROM grades
GROUP BY student_id
ORDER BY student_id
""")
print("\nQ2) Average grade per student (student_id, avg_grade):")
for row in cursor.fetchall():
    print(row)

db.close()