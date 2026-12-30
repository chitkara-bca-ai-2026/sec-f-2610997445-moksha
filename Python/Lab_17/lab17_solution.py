import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")


def log_action(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] {message}\n")


students = {
    "101": {"Name": "Aman", "Marks": [85, 90, 78]},
    "102": {"Name": "Riya", "Marks": [92, 88, 95]},
    "103": {"Name": "Karan", "Marks": [74, 80, 82]}
}


def calculate_results(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


def display_student(roll, student):
    total, average = calculate_results(student["Marks"])
    print("Roll No:", roll, " | Name:", student["Name"].ljust(10), "| Marks:", student["Marks"], "| Total:", total, "| Average: " + str(round(average, 2)) + "%")


def add_student(records, roll, name, marks):
    if roll in records:
        print("[ERROR] Roll Number '" + roll + "' already exists.")
        log_action("Add student failed - Roll No " + roll + " already exists")
    else:
        records[roll] = {"Name": name, "Marks": marks}
        print("[SUCCESS] Student '" + name + "' (Roll No: " + roll + ") added successfully.")
        log_action("Added student: " + name + " (Roll No: " + roll + ", Marks: " + str(marks) + ")")


log_action("Program started. Initial students: " + str(len(students)))
print("=" * 50)
print("     STUDENT RECORDS MANAGEMENT SYSTEM")
print("=" * 50)

while True:
    print()
    print("Select an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")
    print()
    choice = input("Enter choice (1-4): ")

    if choice == "1":
        print("--- All Student Records ---")
        for roll, student in students.items():
            display_student(roll, student)
        print("Total Students:", len(students))
        log_action("Viewed all student records (Total: " + str(len(students)) + ")")

    elif choice == "2":
        print("--- Add New Student ---")
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        print("Enter marks for 3 subjects:")
        m1 = int(input("  Subject 1: "))
        m2 = int(input("  Subject 2: "))
        m3 = int(input("  Subject 3: "))
        add_student(students, roll, name, [m1, m2, m3])

    elif choice == "3":
        roll = input("Enter Roll Number to search: ")
        student = students.get(roll)
        if student:
            print("[RECORD FOUND]")
            display_student(roll, student)
            log_action("Searched student Roll No " + roll + " - Found (" + student["Name"] + ")")
        else:
            print("[ERROR] No student found with Roll Number '" + roll + "'.")
            log_action("Searched student Roll No " + roll + " - Not found")

    elif choice == "4":
        print("Thank you for using the Student Records System. Goodbye!")
        log_action("Exited Student Records Management System.")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 4.")
        log_action('Invalid menu choice entered: "' + choice + '"')