import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

try:
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"), database=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD")
    )

    cursor = conn.cursor()
    print("Connection Successful")
except Exception as e:
    print(f"Connection failed: {e}")
    exit()


def show_menu():
    print("\n... Student Management System ...")
    print("1. View all students")
    print("2. Add a new student")
    print("3. Update a student")
    print("4. Delete a student")
    print("5. Exit")


def view_students():
    cursor.execute("SELECT * FROM students;")
    results = cursor.fetchall()
    print("\n... All Students ...")
    for row in results:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | City: {row[3]}")


def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    city = input("Enter student city: ")

    cursor.execute(
        """
        INSERT INTO students(name, age, city)
        VALUES (%s, %s, %s);
    """,
        (name, age, city),
    )

    conn.commit()
    print(f"\n{name} added successfully")


def update_student():
    student_id = input("Enter a student ID to update: ")
    name = input("Enter new name: ")
    age = input("Enter new age: ")
    city = input("Enter new city: ")

    cursor.execute(
        """
        UPDATE students
        SET name = %s, age = %s, city = %s
        WHERE id = %s;
    """,
        (name, age, city, student_id),
    )

    conn.commit()
    print(f"\nStudent ID {student_id} updated successfully")


def delete_student():
    student_id = input("Enter student ID to delete: ")

    cursor.execute(
        """
        DELETE FROM students
        WHERE id = %s;
    """,
        (student_id,),
    )
    conn.commit()

    print(f"\nStudent ID {student_id} deleted successfully")


while True:
    show_menu()
    choice = input("\nEnter your choice: ")

    if choice == "1":
        view_students()
    elif choice == "2":
        add_student()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        cursor.close()
        conn.close()
        print("Goodbye")
        break
    else:
        print("Invalid choice, Try again")
