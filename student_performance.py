name = input("Enter student name: ")
age = int(input("Enter student age: "))

maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

total = maths + science + english
average = total / 3

if maths < 35 or science < 35 or english < 35:
    result = "Fail"
else:
    result = "Pass"

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "D"

print("STUDENT REPORT")
print("Name:", name)
print("Age:", age)
print("Total Marks:", total, "/ 300")
print("Average:", round(average, 2))
print("Result:", result)
print("Grade:", grade)
