import os

students = []

# Load students from file
if os.path.exists("students.txt"):
    with open("students.txt", "r") as file:
        for line in file:
            students.append(line.strip())


def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(student + "\n")


while True:

    print("\n========== Student Management System ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Add Student
    if choice == "1":

        name = input("Enter student name: ").strip()

        if name == "":
            print("Student name cannot be empty.")

        elif name in students:
            print("Student already exists.")

        else:
            students.append(name)
            save_students()
            print("Student added successfully!")

    # View Students
    elif choice == "2":

        if len(students) == 0:
            print("No students found.")

        else:
            print("\n------ Student List ------")

            for i, student in enumerate(students, start=1):
                print(f"{i}. {student}")

    # Search Student
    elif choice == "3":

        search = input("Enter student name to search: ").strip()

        if search in students:
            print(f"{search} found in the student list.")

        else:
            print(f"{search} not found.")

    # Update Student
    elif choice == "4":

        old_name = input("Enter student name to update: ").strip()

        if old_name in students:

            new_name = input("Enter new student name: ").strip()

            index = students.index(old_name)

            students[index] = new_name

            save_students()

            print("Student updated successfully!")

        else:
            print("Student not found.")

    # Delete Student
    elif choice == "5":

        delete_name = input("Enter student name to delete: ").strip()

        if delete_name in students:

            students.remove(delete_name)

            save_students()

            print("Student deleted successfully!")

        else:
            print("Student not found.")

    # Exit
    elif choice == "6":

        print("Thank you for using Student Management System.")
        break

    else:

        print("Invalid choice! Please enter a number between 1 and 6.")