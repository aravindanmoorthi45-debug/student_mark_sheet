
import csv
import os

print("STUDENT MANAGEMENT SYSTEM")
print("-------------------------")

print("1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Exit")

choice = input("Enter your choice: ")

if choice == "1":
    name = input("Enter Student Name: ")
    reg_no = input("Enter Register Number: ")
    department = input("Enter Department: ")

    print("\nStudent Details")
    print("Name:", name)
    print("Register Number:", reg_no)
    print("Department:", department)

    with open("management.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, reg_no, department])

    print("Student saved successfully!")
   
else:
    print("Invalid option")

