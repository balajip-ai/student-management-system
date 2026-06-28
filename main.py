students = []

while True:
    print ("\n==== Student Management System ====")
    print ("1. Add Student")
    print ("2. View Student")
    print ("3. Search Student")
    print ("4. Exit")

    choice = input("Enter your choice: ")
    
    if choice == "1":
        name = input ("Enter student name: ")
        students.append(name)
        print("Student added  successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No student found.")
        else:
            print("\nStudent List:")
            for student in students:
                print(student)

    elif choice == "3":
        search = input("Enter student name to search: ")
        if search in students:
            print(search, "found")
        else:
            print(search, "not found")

    elif choice == "4":
        print("Thank you")
        break
    else:
        print("Invalid choice!")
