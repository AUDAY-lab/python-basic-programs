grades = {}

while True:
    print("\nOptions:\n1. Add/Update Student\n2. View Grades\n3. Exit")
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        grades[name] = grade
        print(f"Student '{name}' added/updated.")
    elif choice == "2":
        print("\nStudent Grades:")
        for student, grade in grades.items():
            print(f"{student}: {grade}")
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")
