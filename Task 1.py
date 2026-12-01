
# ============================================
# STUDENT GRADE ANALYZER
# Internship Project - Week 1
# Codomax Digital Solutions
# ============================================

# Grade boundaries (out of 100)
PASS_MARK = 40


# Function to calculate total marks
def calculate_total(marks):
    return sum(marks)


# Function to calculate average marks
def calculate_average(marks):
    return calculate_total(marks) / len(marks)


# Function to determine grade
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
    elif average >= PASS_MARK:
        return "E"
    else:
        return "F"


# Function to determine pass or fail
def check_result(marks):
    if all(mark >= PASS_MARK for mark in marks):
        return "PASS"
    else:
        return "FAIL"


# Function to collect student details
def get_student_details():
    print("\nEnter Student Details")

    name = input("Student Name: ").strip()
    roll_number = input("Roll Number: ").strip()

    while not name or not roll_number:
        print("Name and roll number cannot be empty.")
        name = input("Student Name: ").strip()
        roll_number = input("Roll Number: ").strip()

    subjects = ["English", "Mathematics", "Computer Science",
                "Physics", "Chemistry"]

    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Please enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input. Please enter a number.")

    # Store student information in a dictionary
    student = {
        "name": name,
        "roll_number": roll_number,
        "subjects": subjects,
        "marks": marks,
        "total": calculate_total(marks),
        "average": calculate_average(marks),
        "grade": calculate_grade(calculate_average(marks)),
        "result": check_result(marks)
    }

    return student


# Function to display individual report
def display_report(student):
    print("\n" + "=" * 45)
    print("          STUDENT PERFORMANCE REPORT")
    print("=" * 45)

    print(f"Student Name : {student['name']}")
    print(f"Roll Number  : {student['roll_number']}")

    print("-" * 45)
    print("SUBJECT-WISE MARKS")
    print("-" * 45)

    for subject, mark in zip(student["subjects"], student["marks"]):
        print(f"{subject:<25} {mark:>8.2f}")

    print("-" * 45)
    print(f"Total Marks  : {student['total']:.2f}/500")
    print(f"Average      : {student['average']:.2f}%")
    print(f"Grade        : {student['grade']}")
    print(f"Result       : {student['result']}")
    print("=" * 45)


# Function to display class performance
def display_class_summary(students):
    print("\n" + "=" * 55)
    print("                 CLASS PERFORMANCE SUMMARY")
    print("=" * 55)

    total_students = len(students)

    class_average = sum(
        student["average"] for student in students
    ) / total_students

    passed_students = sum(
        1 for student in students
        if student["result"] == "PASS"
    )

    failed_students = total_students - passed_students

    highest_student = max(
        students, key=lambda student: student["average"]
    )

    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_students}")
    print(f"Failed         : {failed_students}")
    print(f"Class Average  : {class_average:.2f}%")

    print("-" * 55)
    print(f"Top Performer  : {highest_student['name']}")
    print(f"Highest Average: {highest_student['average']:.2f}%")

    print("-" * 55)
    print("STUDENT RANKING")
    print("-" * 55)

    ranked_students = sorted(
        students,
        key=lambda student: student["average"],
        reverse=True
    )

    for rank, student in enumerate(ranked_students, start=1):
        print(
            f"{rank}. {student['name']:<20} "
            f"{student['average']:.2f}% "
            f"({student['grade']})"
        )

    print("=" * 55)


# Main application
def main():
    students = []

    print("=" * 45)
    print("       STUDENT GRADE ANALYZER")
    print("          Python Project")
    print("=" * 45)

    while True:
        print("\nMAIN MENU")
        print("1. Add Student")
        print("2. View All Student Reports")
        print("3. View Class Performance Summary")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            student = get_student_details()

            # Prevent duplicate roll numbers
            if any(
                s["roll_number"] == student["roll_number"]
                for s in students
            ):
                print("Error: Roll number already exists.")
            else:
                students.append(student)
                print("\nStudent added successfully!")
                display_report(student)

        elif choice == "2":
            if not students:
                print("\nNo student records available.")
            else:
                for student in students:
                    display_report(student)

        elif choice == "3":
            if not students:
                print("\nNo student records available.")
            else:
                display_class_summary(students)

        elif choice == "4":
            print("\nThank you for using Student Grade Analyzer!")
            print("Application closed.")
            break

        else:
            print("\nInvalid choice. Please select 1-4.")


# Run the application
if __name__ == "__main__":
    main()
