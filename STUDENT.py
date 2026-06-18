from utils import display_student

students = []

def add_student():

    name = input("Enter Student Name: ")
    rollno = int(input("Enter Roll No: "))
    depart = input("Enter Department: ")
    sem = int(input("Enter Semester: "))
    course = input("Enter Course: ")
    mark = int(input("Enter Mark: "))

    activity1 = input("Enter Activity 1: ")
    activity2 = input("Enter Activity 2: ")

    activities = {activity1, activity2}

    student = {
        "Student Name": name,
        "Student Roll No": rollno,
        "Department": depart,
        "Semester": sem,
        "Course": course,
        "Subjects": ("Java", "Python", "HTML", "SQL", "Power BI"),
        "Mark": mark,
        "Activities": activities
    }

    students.append(student)

    file = open("students.txt", "a")
    file.write(str(student) + "\n")
    file.close()

    print("Student Added Successfully!")


def update_student():

    rollno = int(input("Enter Roll No to Update: "))

    for student in students:

        if student["Student Roll No"] == rollno:

            print("1. Name")
            print("2. Department")
            print("3. Semester")
            print("4. Course")
            print("5. Mark")

            choice = int(input("Enter Your Choice: "))

            if choice == 1:
                student["Student Name"] = input("Enter New Name: ")

            elif choice == 2:
                student["Department"] = input("Enter New Department: ")

            elif choice == 3:
                student["Semester"] = int(input("Enter New Semester: "))

            elif choice == 4:
                student["Course"] = input("Enter New Course: ")

            elif choice == 5:
                student["Mark"] = int(input("Enter New Mark: "))

            print("Student Details Updated Successfully!")
            return

    print("Student Not Found!")


def search_student():

    rollno = int(input("Enter Roll No to Search: "))

    for student in students:

        if student["Student Roll No"] == rollno:
            print("Student Found!")
            display_student(student)
            return

    print("Student Not Found!")


def delete_student():

    rollno = int(input("Enter Roll No to Delete: "))

    for student in students:

        if student["Student Roll No"] == rollno:
            students.remove(student)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")


def load_students():

    try:
        file = open("students.txt", "r")
        print("\nSaved Student Records:\n")
        print(file.read())
        file.close()

    except FileNotFoundError:
        print("No student records found.")




while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Display Students")
    print("6. Load Student Records")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        update_student()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":

        if len(students) == 0:
            print("No Student Records Found!")

        else:
            print("\nStudent Details:\n")
            for student in students:
                display_student(student)

    elif choice == "6":
        load_students()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Enter 1 to 7.")
