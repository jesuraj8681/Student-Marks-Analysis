
students = []
subjects = ["Python", "Java", "Data Structures",
            "Mathematics", "AI"]
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"
def add_student():
    name = input("Enter student name: ")
    register = input("Enter register number: ")

    marks = {}

    for subject in subjects:
        while True:
            try:
                mark = int(input("Enter " + subject + " marks: "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                print("Enter marks between 0 and 100.")
            except ValueError:
                print("Enter a valid number.")

    total = sum(marks.values())
    average = total / len(subjects)

    grade = calculate_grade(average)

    if all(mark >= 35 for mark in marks.values()):
        result = "PASS"
    else:
        result = "FAIL"

    student = {
        "name": name,
        "register": register,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "result": result
    }

    students.append(student)

    print("\nStudent added successfully!")
def display_report():
    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        print("\n------ STUDENT REPORT ------")
        print("Name:", student["name"])
        print("Register Number:", student["register"])

        print("\nSubject Marks:")
        for subject, mark in student["marks"].items():
            print(subject, ":", mark)

        print("\nTotal Marks:", student["total"], "/ 500")
        print("Average:", round(student["average"], 2))
        print("Grade:", student["grade"])
        print("Result:", student["result"])
        print("----------------------------")
while True:
    print("\n===== STUDENT MARKS ANALYSIS =====")
    print("1. Add Student")
    print("2. Display Student Reports")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_report()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
