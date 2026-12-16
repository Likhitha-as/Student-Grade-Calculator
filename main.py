
# ============================================================
#              STUDENT GRADE CALCULATOR
# ============================================================

import csv

SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")
students = {}


# ------------------------------------------------------------
# FUNCTION 1: Calculate grade
# ------------------------------------------------------------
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


# ------------------------------------------------------------
# FUNCTION 2: Calculate student result
# ------------------------------------------------------------
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    highest = max(marks)
    lowest = min(marks)

    grade = calculate_grade(average)

    if lowest >= 40:
        status = "PASS"
    else:
        status = "FAIL"

    return total, average, highest, lowest, grade, status


# ------------------------------------------------------------
# FUNCTION 3: Get valid marks
# ------------------------------------------------------------
def get_valid_marks(subject):

    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# ------------------------------------------------------------
# FUNCTION 4: Add a new student
# ------------------------------------------------------------
def add_student():

    roll_no = input("\nEnter Student Roll Number: ").strip()

    if roll_no == "":
        print("Roll number cannot be empty!")
        return

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ").strip()

    if name == "" or name.replace(" ", "").isdigit():
        print("Please enter a valid student name!")
        return

    marks = []

    print("\nEnter marks for each subject:")

    for subject in SUBJECTS:
        mark = get_valid_marks(subject)
        marks.append(mark)

    while True:
        try:
            attendance = float(input("Enter attendance percentage (0-100): "))

            if 0 <= attendance <= 100:
                break
            else:
                print("Attendance must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    students[roll_no] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("\nStudent added successfully!")


# ------------------------------------------------------------
# FUNCTION 5: Display individual student result
# ------------------------------------------------------------
def display_student():

    roll_no = input("\nEnter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]
    marks = student["marks"]

    total, average, highest, lowest, grade, status = calculate_result(marks)

    print("\n========== STUDENT RESULT ==========")
    print("Roll Number :", roll_no)
    print("Name        :", student["name"])

    print("\nSubject-wise Marks:")

    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {marks[i]}")

    print("------------------------------------")
    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)
    print("Result      :", status)
    print("Attendance  :", student["attendance"], "%")
    print("====================================")


# ------------------------------------------------------------
# FUNCTION 6: Display all students
# ------------------------------------------------------------
def display_all_students():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ ALL STUDENTS ================")
    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Grade':10}{'Status'}")
    print("-" * 65)

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]
        grade = result[4]
        status = result[5]

        print(f"{roll_no:12}{student['name']:20}{average:<12.2f}{grade:10}{status}")

    print("=" * 65)


# ------------------------------------------------------------
# FUNCTION 7: Class performance analysis
# ------------------------------------------------------------
def class_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    averages = []
    passed = 0
    failed = 0

    for student in students.values():

        result = calculate_result(student["marks"])
        averages.append(result[1])

        if result[5] == "PASS":
            passed += 1
        else:
            failed += 1

    total_students = len(students)

    class_average = sum(averages) / total_students
    highest_average = max(averages)
    lowest_average = min(averages)

    pass_percentage = (passed / total_students) * 100

    print("\n========== CLASS PERFORMANCE ==========")
    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average :", lowest_average)
    print("Passed         :", passed)
    print("Failed         :", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")
    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 8: Find class topper
# ------------------------------------------------------------
def find_topper():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    topper_roll = ""
    topper_average = -1

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]

        if average > topper_average:
            topper_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    print("\n========== CLASS TOPPER ==========")
    print("Roll Number :", topper_roll)
    print("Name        :", topper["name"])
    print("Average     :", round(topper_average, 2))
    print("Grade       :", calculate_grade(topper_average))
    print("==================================")


# ------------------------------------------------------------
# FUNCTION 9: Delete student
# ------------------------------------------------------------
def delete_student():

    roll_no = input("\nEnter Roll Number to delete: ").strip()

    if roll_no in students:
        del students[roll_no]
        print("Student record deleted successfully!")
    else:
        print("Student not found!")


# ------------------------------------------------------------
# FUNCTION 10: Update student marks
# ------------------------------------------------------------
def update_student_marks():

    roll_no = input("\nEnter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    print("\nSubjects:")

    for i, subject in enumerate(SUBJECTS, start=1):
        print(i, ".", subject)

    try:
        choice = int(input("Choose subject number: "))

        if choice < 1 or choice > len(SUBJECTS):
            print("Invalid subject number!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    subject_index = choice - 1
    subject = SUBJECTS[subject_index]

    new_mark = get_valid_marks(subject)
    students[roll_no]["marks"][subject_index] = new_mark

    print("Marks updated successfully!")


# ------------------------------------------------------------
# FUNCTION 11: Student ranking
# ------------------------------------------------------------
def student_ranking():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    records = []

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])

        records.append((
            roll_no,
            student["name"],
            result[1],
            result[4]
        ))

    records.sort(key=lambda x: x[2], reverse=True)

    print("\n============== STUDENT RANKING ==============")
    print(f"{'Rank':8}{'Roll No':12}{'Name':20}{'Average':12}{'Grade'}")
    print("-" * 65)

    previous_average = None
    rank = 0

    for position, record in enumerate(records, start=1):

        roll_no, name, average, grade = record

        if average != previous_average:
            rank = position

        print(f"{rank:<8}{roll_no:12}{name:20}{average:<12.2f}{grade}")

        previous_average = average

    print("=" * 65)


# ------------------------------------------------------------
# FUNCTION 12: Subject-wise analysis
# ------------------------------------------------------------
def subject_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n========== SUBJECT-WISE ANALYSIS ==========")

    for i, subject in enumerate(SUBJECTS):

        marks_list = []

        for student in students.values():
            marks_list.append(student["marks"][i])

        average = sum(marks_list) / len(marks_list)
        highest = max(marks_list)
        lowest = min(marks_list)

        topper_index = marks_list.index(highest)
        topper_name = list(students.values())[topper_index]["name"]

        passed = sum(1 for mark in marks_list if mark >= 40)
        failed = len(marks_list) - passed

        print("\nSubject:", subject)
        print("Average Marks :", round(average, 2))
        print("Highest Marks :", highest)
        print("Lowest Marks  :", lowest)
        print("Topper        :", topper_name)
        print("Passed        :", passed)
        print("Failed        :", failed)

    print("\n============================================")


# ------------------------------------------------------------
# FUNCTION 13: Scholarship eligibility
# ------------------------------------------------------------
def scholarship_eligibility():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n========== SCHOLARSHIP ELIGIBILITY ==========")

    found = False

    for roll_no, student in students.items():

        marks = student["marks"]
        result = calculate_result(marks)
        average = result[1]

        if (average >= 85 and
            marks[0] >= 80 and
            marks[1] >= 80 and
            result[5] == "PASS"):

            print("\nRoll Number :", roll_no)
            print("Name        :", student["name"])
            print("Average     :", round(average, 2))
            print("Eligible for Scholarship")

            found = True

    if not found:
        print("No students are eligible for scholarship.")

    print("=============================================")


# ------------------------------------------------------------
# FUNCTION 14: Re-examination management
# ------------------------------------------------------------
def reexamination():

    roll_no = input("\nEnter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]
    marks = student["marks"]

    failed_subjects = []

    for i in range(len(SUBJECTS)):

        if marks[i] < 40:
            failed_subjects.append(i)

    if len(failed_subjects) == 0:
        print("This student has passed all subjects!")
        return

    print("\nFailed Subjects:")

    for i in failed_subjects:
        print(SUBJECTS[i], ":", marks[i])

    print("\nEnter new marks for failed subjects only:")

    for i in failed_subjects:
        new_mark = get_valid_marks(SUBJECTS[i])
        student["marks"][i] = new_mark

    result = calculate_result(student["marks"])

    print("\n========== UPDATED RESULT ==========")
    print("Name    :", student["name"])
    print("Average :", round(result[1], 2))
    print("Grade   :", result[4])
    print("Result  :", result[5])
    print("====================================")


# ------------------------------------------------------------
# FUNCTION 15: Compare two students
# ------------------------------------------------------------
def compare_students():

    roll1 = input("\nEnter first student roll number: ").strip()
    roll2 = input("Enter second student roll number: ").strip()

    if roll1 not in students or roll2 not in students:
        print("One or both students not found!")
        return

    if roll1 == roll2:
        print("Please enter two different roll numbers!")
        return

    student1 = students[roll1]
    student2 = students[roll2]

    result1 = calculate_result(student1["marks"])
    result2 = calculate_result(student2["marks"])

    print("\n========== STUDENT COMPARISON ==========")
    print(f"{'Subject':20}{student1['name']:15}{student2['name']:15}")
    print("-" * 50)

    for i, subject in enumerate(SUBJECTS):

        mark1 = student1["marks"][i]
        mark2 = student2["marks"][i]

        print(f"{subject:20}{mark1:<15}{mark2:<15}")

    print("-" * 50)
    print(f"{'Average':20}{result1[1]:<15.2f}{result2[1]:<15.2f}")

    if result1[1] > result2[1]:
        print(student1["name"], "has the higher average.")
    elif result2[1] > result1[1]:
        print(student2["name"], "has the higher average.")
    else:
        print("Both students have the same average.")

    print("========================================")


# ------------------------------------------------------------
# FUNCTION 16: Attendance management
# ------------------------------------------------------------
def attendance_management():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n========== ATTENDANCE MANAGEMENT ==========")
    print(f"{'Roll No':12}{'Name':20}{'Attendance':15}{'Eligibility'}")
    print("-" * 65)

    for roll_no, student in students.items():

        attendance = student["attendance"]

        if attendance >= 75:
            eligibility = "Eligible"
        else:
            eligibility = "Not Eligible"

        print(f"{roll_no:12}{student['name']:20}{attendance:<15.2f}{eligibility}")

    print("\nMinimum attendance required: 75%")
    print("===========================================")


# ------------------------------------------------------------
# FUNCTION 17: Export results to CSV
# ------------------------------------------------------------
def export_results():

    if len(students) == 0:
        print("\nNo student records available to export!")
        return

    filename = "student_results.csv"

    headers = [
        "Roll Number",
        "Name"
    ]

    headers.extend(SUBJECTS)

    headers.extend([
        "Total",
        "Average",
        "Highest",
        "Lowest",
        "Grade",
        "Result"
    ])

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)
        writer.writerow(headers)

        for roll_no, student in students.items():

            marks = student["marks"]
            result = calculate_result(marks)

            row = [
                roll_no,
                student["name"]
            ]

            row.extend(marks)

            row.extend([
                result[0],
                round(result[1], 2),
                result[2],
                result[3],
                result[4],
                result[5]
            ])

            writer.writerow(row)

    print("\nResults exported successfully to", filename)
    import os
    def download_csv(filename):
        if not os.path.exists(filename):
            print("CSV file not found!")
            return
        try:
            import importlib
            colab_files=importlib.import_module("google.colab.files")
            colab_files.download(filename)
        except ImportError:
            print(f"CSV file saved successfully: {filename}")
            print("File location:", os.path.abspath(filename))



# ------------------------------------------------------------
# MAIN PROGRAM: 15-OPTION MENU
# ------------------------------------------------------------
def main():

    while True:

        print("\n")
        print("========================================")
        print("       STUDENT GRADE CALCULATOR")
        print("========================================")

        print("1.  Add Student")
        print("2.  Display Student Result")
        print("3.  Display All Students")
        print("4.  Class Performance Analysis")
        print("5.  Find Class Topper")
        print("6.  Delete Student")
        print("7.  Update Student Marks")
        print("8.  Student Ranking")
        print("9.  Subject-Wise Analysis")
        print("10. Scholarship Eligibility")
        print("11. Re-Examination Management")
        print("12. Compare Two Students")
        print("13. Attendance Management")
        print("14. Export Results to CSV")
        print("15. Exit")

        print("========================================")

        choice = input("Enter your choice (1-15): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_student()

        elif choice == "3":
            display_all_students()

        elif choice == "4":
            class_analysis()

        elif choice == "5":
            find_topper()

        elif choice == "6":
            delete_student()

        elif choice == "7":
            update_student_marks()

        elif choice == "8":
            student_ranking()

        elif choice == "9":
            subject_analysis()

        elif choice == "10":
            scholarship_eligibility()

        elif choice == "11":
            reexamination()

        elif choice == "12":
            compare_students()

        elif choice == "13":
            attendance_management()

        elif choice == "14":
            export_results()

        elif choice == "15":
            print("\nThank you for using Student Grade Calculator!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 15.")


# ------------------------------------------------------------
# START THE APPLICATION
# ------------------------------------------------------------
main()
