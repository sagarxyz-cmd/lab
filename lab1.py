import sqlite3

# Create database connection
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER,
    name TEXT,
    status TEXT
)
""")

# Insert records
students = [
    (1, "Alice", "Present"),
    (2, "Bob", "Absent"),
    (3, "Charlie", "Present"),
    (4, "David", "Absent"),
    (5, "Eva", "Present")
]

cursor.executemany(
    "INSERT INTO attendance VALUES (?, ?, ?)",
    students
)

# Save changes
conn.commit()

# Close connection
conn.close()

print("Attendance database setup completed.")


# -----------------------------
# Attendance Query Agent
# -----------------------------

import sqlite3

# Connect to existing database
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# Database Query Agent
def attendance_agent(query):

    query = query.lower()

    if query == "present students":
        cursor.execute(
            "SELECT * FROM attendance WHERE status = ?",
            ("Present",)
        )
        return cursor.fetchall()

    elif query == "absent students":
        cursor.execute(
            "SELECT * FROM attendance WHERE status = ?",
            ("Absent",)
        )
        return cursor.fetchall()

    elif query.startswith("attendance of"):
        name = query.replace("attendance of", "").strip().title()

        cursor.execute(
            "SELECT * FROM attendance WHERE name = ?",
            (name,)
        )
        return cursor.fetchall()

    else:
        return "Query not understood."

# Testing hello op
print(attendance_agent("present teachers "))
print(attendance_agent("absent students"))
print(attendance_agent("attendance of Alice"))

# Close connection
conn.close()