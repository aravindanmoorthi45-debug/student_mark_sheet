import csv
import os
print("STUDENT MARK SHEET GENERATOR")
print("-----------------------------")

name = input("Enter Student Name: ")
reg_no = input("Enter Register Number: ")

print("\nEnter Subject Marks")

tamil = int(input("Enter Tamil Mark: "))
english = int(input("Enter English Mark: "))
maths = int(input("Enter Maths Mark: "))
python = int(input("Enter Python Mark: "))
computer = int(input("Enter Computer Science Mark: "))

print("\n----- STUDENT DETAILS -----")
print("Name:", name)
print("Register Number:", reg_no)

print("\n----- SUBJECT MARKS -----")
print("Tamil:", tamil)
print("English:", english)
print("Maths:", maths)
print("Python:", python)
print("Computer Science:", computer)

total = tamil + english + maths + python + computer

average = total / 5

print("\n----- RESULT -----")
print("Total Marks:", total, "/ 500")
print("Average:", average)

if tamil < 35 or english < 35 or maths < 35 or python < 35 or computer < 35:
    result = "Fail"
    grade = "F"

elif average >= 90:
    result = "Pass"
    grade = "A+"

elif average >= 80:
    result = "Pass"
    grade = "A"

elif average >= 70:
    result = "Pass"
    grade = "B"

elif average >= 60:
    result = "Pass"
    grade = "C"

else:
    result = "Pass"
    grade = "D"

print("\n----- FINAL RESULT -----")
print("Grade:", grade)
print("Result:", result)

file_exists = os.path.exists("students.csv")

with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "Name", "Register Number",
            "Tamil", "English", "Maths",
            "Python", "Computer Science",
            "Total", "Average", "Grade", "Result"
        ])

    writer.writerow([
        name, reg_no,
        tamil, english, maths,
        python, computer,
        total, average, grade, result
    ])

print("Student details saved successfully!")

print("\n")
print("=" * 40)
print("          STUDENT MARK SHEET")
print("=" * 40)

print("Student Name    :", name)
print("Register Number :", reg_no)

print("-" * 40)
print("SUBJECT                  MARKS")
print("-" * 40)

print("Tamil                    ", tamil)
print("English                  ", english)
print("Maths                    ", maths)
print("Python                   ", python)
print("Computer Science         ", computer)

print("-" * 40)
print("Total Marks       :", total, "/ 500")
print("Percentage        :", average, "%")
print("Grade             :", grade)
print("Result            :", result)
print("=" * 40)
print("       END OF MARK SHEET")
print("=" * 40)
