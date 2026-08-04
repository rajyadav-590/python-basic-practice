students = {}
def add_student():
    try:
        roll_no = input("Enter Roll Number: ")

        if roll_no in students:
            print("Student already exists!")
            return
        name = input("Enter Name: ")
        branch = input("Enter Branch: ")
        marks = float(input("Enter Marks: "))
        students[roll_no] = {
            "Name": name,
            "Branch": branch,
            "Marks": marks
        }
        print("Student added successfully!")
    except ValueError:
        print("Invalid marks entered!")

def display_students():
    if len(students) == 0:
        print("No student records found.")
        return
    print("\n----- Student Records -----")
    for roll_no, details in students.items():
        print(f"""
Roll No : {roll_no}
Name    : {details['Name']}
Branch  : {details['Branch']}
Marks   : {details['Marks']}
-----------------------------
""")
def search_student():
    name = input("Enter student name to search: ")
    found = False
    for roll_no, details in students.items():
        if details["Name"].lower() == name.lower():
            print("\nStudent Found")
            print(f"Roll No : {roll_no}")
            print(f"Name    : {details['Name']}")
            print(f"Branch  : {details['Branch']}")
            print(f"Marks   : {details['Marks']}")
            found = True
    if not found:
        print("Student not found.")

def delete_student():
    roll_no = input("Enter Roll Number to delete: ")
    if roll_no in students:
        del students[roll_no]
        print("Student record deleted successfully.")
    else:
        print("Student not found.")


while True:
    print("""
========= Student Record Management =========
1. Add Student
2. Display All Students
3. Search Student by Name
4. Delete Student
5. Exit
=============================================
""")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            delete_student()

        elif choice == 5:
            print("Thank you for using the Student Record Management System.")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

    except ValueError:
        print("Please enter a valid number.")