import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "student_marks.txt")


def store_student(filename, name, marks):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print("[ERROR] File '" + os.path.basename(filename) + "' not found.")
        return
    names = []
    marks_list = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            names.append(parts[0].strip())
            marks_list.append(int(parts[1].strip()))
    if len(marks_list) == 0:
        print("No student records found.")
        return
    print("-" * 12 + " STUDENT MARKS LEDGER " + "-" * 12)
    print(f"{'No.':<5}{'Student Name':<18}{'Marks Obtained'}")
    print("-" * 46)
    for i in range(len(names)):
        print(f"{i + 1:<5}{names[i]:<18}{marks_list[i]}")
    print("-" * 46)
    total_marks = sum(marks_list)
    avg = total_marks / len(marks_list)
    print(f"Total Students : {len(marks_list)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {avg:.2f}")


print("=" * 40)
print("   STUDENT MARKS FILE HANDLING TOOL")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. Add & Store Student Marks")
    print("2. Display Records & Class Average")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        name = input("Enter Student Name: ").strip()
        if name == "":
            print("[ERROR] Student name cannot be empty.")
            continue
        try:
            marks = int(input("Enter Marks (0-100): "))
        except ValueError:
            print("[ERROR] Marks must be an integer.")
            continue
        if marks < 0 or marks > 100:
            print("[ERROR] Marks must be between 0 and 100.")
        else:
            store_student(FILENAME, name, marks)

    elif choice == "2":
        display_and_calculate_average(FILENAME)

    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 3.")
