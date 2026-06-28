students = []


def add_student():
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if student_id == "":
        print("ID cannot be empty!")
        return

    # Duplicate ID Check
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()

    if name == "":
        print("Name cannot be empty!")
        return

    branch = input("Enter Branch (CSE/IT/ECE/etc): ").strip().upper()

    semester = input("Enter Semester: ").strip()

    email = input("Enter Email: ").strip()

    phone = input("Enter Phone Number: ").strip()

    student = {
        "id": student_id,
        "name": name,
        "branch": branch,
        "semester": semester,
        "email": email,
        "phone": phone
    }

    students.append(student)

    print("Student Added Successfully!")


def view_students():

    if len(students) == 0:
        print("\nNo Students Found!")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print(f"ID        : {student['id']}")
        print(f"Name      : {student['name']}")
        print(f"Branch    : {student['branch']}")
        print(f"Semester  : {student['semester']}")
        print(f"Email     : {student['email']}")
        print(f"Phone     : {student['phone']}")
        print("-" * 40)


def search_student():

    print("\n===== SEARCH STUDENT =====")
    print("1. Search by ID")
    print("2. Search by Name")
    print("3. Search by Branch")

    choice = input("Enter Choice: ")

    # Search by ID
    if choice == "1":

        search_id = input("Enter Student ID: ")

        for student in students:

            if student["id"] == search_id:

                print("\nStudent Found")
                print(student)
                return

        print("Student Not Found!")

    # Search by Name
    elif choice == "2":

        search_name = input("Enter Name: ").lower()

        found = False

        for student in students:

            if search_name in student["name"].lower():

                print("\nStudent Found")
                print(student)
                print("-" * 40)

                found = True

        if not found:
            print("No Student Found!")

    # Search by Branch
    elif choice == "3":

        search_branch = input("Enter Branch: ").upper()

        found = False

        for student in students:

            if student["branch"] == search_branch:

                print(student)
                print("-" * 40)

                found = True

        if not found:
            print("No Student Found!")

    else:
        print("Invalid Choice!")


def update_student():

    update_id = input("Enter Student ID to Update: ")

    for student in students:

        if student["id"] == update_id:

            print("\nCurrent Details")
            print(student)

            new_name = input("Enter New Name (Press Enter to keep old): ")

            if new_name != "":
                student["name"] = new_name

            new_branch = input("Enter New Branch (Press Enter to keep old): ")

            if new_branch != "":
                student["branch"] = new_branch.upper()

            new_semester = input("Enter New Semester (Press Enter to keep old): ")

            if new_semester != "":
                student["semester"] = new_semester

            print("Student Updated Successfully!")

            return

    print("Student Not Found!")


def delete_student():

    delete_id = input("Enter Student ID to Delete: ")

    for student in students:

        if student["id"] == delete_id:

            confirm = input(
                f"Are you sure you want to delete {student['name']}? (Y/N): "
            )

            if confirm.upper() == "Y":

                students.remove(student)

                print("Student Deleted Successfully!")

            else:
                print("Deletion Cancelled!")

            return

    print("Student Not Found!")


def statistics():

    print("\n===== STATISTICS =====")

    total_students = len(students)

    print("Total Students :", total_students)

    branch_count = {}

    for student in students:

        branch = student["branch"]

        if branch in branch_count:
            branch_count[branch] += 1
        else:
            branch_count[branch] = 1

    print("\nStudents Branch-wise:")

    for branch, count in branch_count.items():
        print(f"{branch} : {count}")


# MAIN PROGRAM

while True:

    print("\n")
    print("=" * 50)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Statistics")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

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
        statistics()

    elif choice == "7":
        print("\nThank You For Using Student Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")