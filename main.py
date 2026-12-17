
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("placement.db")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    branch TEXT NOT NULL,
    cgpa REAL NOT NULL,
    email TEXT NOT NULL
)
""")

conn.commit()

# Add a new student
def add_student():
    print("\n--- Add New Student ---")

    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    branch = input("Enter Branch: ").strip()
    email = input("Enter Email: ").strip()

    try:
        cgpa = float(input("Enter CGPA (0-10): "))

        if not student_id or not name or not branch or not email:
            print("All fields are required!")
            return

        if not 0 <= cgpa <= 10:
            print("CGPA must be between 0 and 10!")
            return

        cursor.execute("""
        INSERT INTO students
        VALUES (?, ?, ?, ?, ?)
        """, (student_id, name, branch, cgpa, email))

        conn.commit()
        print("Student added successfully!")

    except ValueError:
        print("Please enter a valid CGPA!")

    except sqlite3.IntegrityError:
        print("Student ID already exists!")


# View all students
def view_students():
    print("\n--- All Registered Students ---")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent ID:", student[0])
        print("Name:", student[1])
        print("Branch:", student[2])
        print("CGPA:", student[3])
        print("Email:", student[4])


# Search student by ID
def search_student():
    print("\n--- Search Student ---")

    student_id = input("Enter Student ID: ").strip()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Branch:", student[2])
        print("CGPA:", student[3])
        print("Email:", student[4])
    else:
        print("Student not found!")


# Update student details
def update_student():
    print("\n--- Update Student Details ---")

    student_id = input("Enter Student ID: ").strip()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student not found!")
        return

    print("Enter the new details:")

    name = input("Enter New Name: ").strip()
    branch = input("Enter New Branch: ").strip()
    email = input("Enter New Email: ").strip()

    try:
        cgpa = float(input("Enter New CGPA (0-10): "))

        if not name or not branch or not email:
            print("All fields are required!")
            return

        if not 0 <= cgpa <= 10:
            print("CGPA must be between 0 and 10!")
            return

        cursor.execute("""
        UPDATE students
        SET name = ?, branch = ?, cgpa = ?, email = ?
        WHERE student_id = ?
        """, (name, branch, cgpa, email, student_id))

        conn.commit()
        print("Student details updated successfully!")

    except ValueError:
        print("Please enter a valid CGPA!")


# Delete student record
def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID: ").strip()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM students WHERE student_id = ?",
                (student_id,)
            )
            conn.commit()
            print("Student deleted successfully!")
        else:
            print("Deletion cancelled.")
    else:
        print("Student not found!")


# Check placement eligibility
def check_eligibility():
    print("\n--- Placement Eligibility Check ---")

    student_id = input("Enter Student ID: ").strip()

    cursor.execute(
        "SELECT name, cgpa FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        name, cgpa = student

        print("Student Name:", name)
        print("Student CGPA:", cgpa)

        if cgpa >= 6.0:
            print("Result: Eligible for placement!")
        else:
            print("Result: Not eligible for placement!")
    else:
        print("Student not found!")


# Main menu
while True:
    print("\n===================================")
    print(" STUDENT PLACEMENT MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student Details")
    print("5. Delete Student")
    print("6. Check Placement Eligibility")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        check_eligibility()
    elif choice == "7":
        print("Thank you for using the application!")
        break
    else:
        print("Invalid choice! Please enter 1 to 7.")

conn.close()
