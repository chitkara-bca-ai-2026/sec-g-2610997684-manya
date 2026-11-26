import os

FILENAME = "student_marks.txt"

def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(name + "," + str(marks) + "\n")

    print("Record for", name, "stored successfully!")

def display_and_calculate_average(filename):

    try:
        with open(filename, "r") as file:
            records = file.readlines()

        total_marks = 0
        students = []

        print("STUDENT MARKS LEDGER")
        print("No.   Student Name       Marks Obtained")
  
        for line in records:
            name, marks = line.strip().split(",")
            marks = int(marks)

            students.append((name, marks))
            total_marks += marks

        for i, student in enumerate(students, start=1):
            print(i, "", student[0], "", student[1])

        total_students = len(students)

        if total_students > 0:
            average = total_marks / total_students

            print("Total Students:", total_students)
            print("Total Marks:", total_marks)
            print("Class Average: {:.2f}".format(average))
        else:
            print("No student records found.")

    except FileNotFoundError:
        print("File not found!")

filename = "student_marks.txt"

try:
    with open(filename, "x") as file:
        file.write("Nishtha,85")
        file.write("Manya,92")
        file.write("Muskaan,86")
except FileExistsError:
    pass


while True:
    print("STUDENT MARKS FILE HANDLING TOOL")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average(filename)

    elif choice == "2":
        name = input("Enter Student Name: ")

        try:
            marks = int(input("Enter Marks (0-100): "))

            if marks >= 0 and marks <= 100:
                store_student(filename, name, marks)
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Please enter valid marks.")

    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
