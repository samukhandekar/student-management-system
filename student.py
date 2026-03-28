students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        phone = input("Enter phone number: ")
        address = input("Enter address: ")

        students.append({
            "name": name,
            "roll": roll,
            "phone": phone,
            "address": address
        })

        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found!")
        else:
            print("\nStudent List:")
            for i, s in enumerate(students):
                print(f"\nStudent {i+1}")
                print("Name:", s["name"])
                print("Roll No:", s["roll"])
                print("Phone:", s["phone"])
                print("Address:", s["address"])

    elif choice == "3":
        roll = input("Enter roll number to delete: ")
        found = False

        for s in students:
            if s["roll"] == roll:
                students.remove(s)
                print("Student deleted!")
                found = True
                break

        if not found:
            print("Student not found!")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
