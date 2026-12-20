students = []

n = int(input("Enter number of students: "))

for i in range(n):

    print("\nEnter Student Details")

    name = input("Enter student name: ")
    marks = float(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        continue

    if marks >= 90:
        grade = "A Grade"
    elif marks >= 75:
        grade = "B Grade"
    elif marks >= 50:
        grade = "C Grade"
    else:
        grade = "Fail"

    student = {
        "name": name,
        "marks": marks,
        "grade": grade
    }

    students.append(student)

print("\nSTUDENT RESULTS")

for student in students:
    print("Name:", student["name"])
    print("Marks:", student["marks"])
    print("Grade:", student["grade"])

if len(students) > 0:

    all_marks = [student["marks"] for student in students]

    highest_mark = max(all_marks)
    average_mark = sum(all_marks) / len(all_marks)

    print("\nHighest Mark:", highest_mark)
    print("Average Mark:", round(average_mark, 2))

else:
    print("No valid student records available.")

