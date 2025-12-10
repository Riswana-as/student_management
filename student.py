
students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter your choice: ")

    if choice not in ['1','2','3','4','5','6']:
        print("Invalid choice. Please try again.")
        continue

    if choice == '1':
        student = []
        student.append(input("Enter ID: "))
        student.append(input("Enter Name: "))
        student.append(input("Enter Age: "))
        student.append(input("Enter Course: "))
        student.append(input("Enter Marks: "))
        students.append(student)
        print("✅ Student added!")

    elif choice == '2':
        if not students:
            print("No students available.")
        else:
            print("ID\tName\tAge\tCourse\tMarks")
            for s in students:
                print(f"{s[0]}\t{s[1]}\t{s[2]}\t{s[3]}\t{s[4]}")

    elif choice == '3':
        name = input("Enter name to search: ")
        found = False
        for s in students:
            if s[1] == name:
                print("ID\tName\tAge\tCourse\tMarks")
                print(f"{s[0]}\t{s[1]}\t{s[2]}\t{s[3]}\t{s[4]}")
                found = True
        if not found:
            print("Student not found.")

    elif choice == '4':
        uid = input("Enter Student ID to update: ")
        field = input("Update (name/age/course/marks): ").lower()
        for s in students:
            if s[0] == uid:
                if field == 'name':
                    s[1] = input("Enter new name: ")
                elif field == 'age':
                    s[2] = input("Enter new age: ")
                elif field == 'course':
                    s[3] = input("Enter new course: ")
                elif field == 'marks':
                    s[4] = input("Enter new marks: ")
                else:
                    print("Invalid field.")
                print("✅ Student updated!")
                break
        else:
            print("Student ID not found.")

    elif choice == '5':
        uid = input("Enter Student ID to delete: ")
        for s in students:
            if s[0] == uid:
                students.remove(s)
                print("✅ Student deleted!")
                break
        else:
            print("Student ID not found.")

    elif choice == '6':
        print("Exiting program...")
        break
