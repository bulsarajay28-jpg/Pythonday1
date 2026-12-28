import sqlite3

conn = sqlite3.connect("students_info.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INT,
    name VARCHAR(50),
    department VARCHAR(30),
    year INT,
    marks INT
)
""")

cursor.execute("SELECT COUNT(*) FROM students")

if cursor.fetchone()[0] == 0:
    students = [
        (1, " patel kenish", "CSE", 2, 85),
        (2, " patel daksh", "IT", 3, 90),
        (3, " patel jay ", "CSE", 2, 70),
        (4, " bulsara jay", "ECE", 4, 95),
        (5, "patel krishna", "CSE", 3, 78),
        (6, "raval maan", "IT", 2, 65)
    ]

    cursor.executemany(
        "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
        students
    )

conn.commit()

print("\n1. All Student Records")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

print("\n2. Name and Department")
cursor.execute("SELECT name, department FROM students")
for row in cursor.fetchall():
    print(row)

print("\n3. Students with Marks Greater Than 75")
cursor.execute("SELECT * FROM students WHERE marks > 75")
for row in cursor.fetchall():
    print(row)

print("\n4. CSE Department Students")
cursor.execute("SELECT * FROM students WHERE department = 'CSE'")
for row in cursor.fetchall():
    print(row)

print("\n5. Students Sorted by Marks")
cursor.execute("SELECT * FROM students ORDER BY marks DESC")
for row in cursor.fetchall():
    print(row)

print("\n6. Top 3 Scorers")
cursor.execute(
    "SELECT * FROM students ORDER BY marks DESC LIMIT 3"
)
for row in cursor.fetchall():
    print(row)

conn.close()