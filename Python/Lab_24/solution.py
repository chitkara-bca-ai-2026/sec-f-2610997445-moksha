import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "students_data.csv")


def read_all_students(filename):
    if not os.path.exists(filename):
        print("[ERROR] File '" + os.path.basename(filename) + "' not found.")
        return
    print("-" * 12 + " ALL ENROLLED STUDENTS " + "-" * 12)
    print(f"{'Roll No':<9}{'Name':<12}{'Subject':<12}{'Marks'}")
    print("-" * 47)
    count = 0
    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{row['RollNo']:<9}{row['Name']:<12}{row['Subject']:<12}{row['Marks']}")
            count += 1
    print("-" * 47)
    print("Total Records:", count)


def filter_students_above_threshold(filename, threshold=50):
    if not os.path.exists(filename):
        print("[ERROR] File '" + os.path.basename(filename) + "' not found.")
        return
    print("-" * 10 + f" STUDENTS WITH MARKS > {threshold} " + "-" * 10)
    print(f"{'Roll No':<9}{'Name':<12}{'Subject':<12}{'Marks'}")
    print("-" * 47)
    count = 0
    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row['Marks']) > threshold:
                print(f"{row['RollNo']:<9}{row['Name']:<12}{row['Subject']:<12}{row['Marks']}")
                count += 1
    print("-" * 47)
    print("Qualified Students Count:", count)


print("=" * 40)
print("    STUDENT RESULT ANALYSIS SYSTEM")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        read_all_students(FILENAME)

    elif choice == "2":
        filter_students_above_threshold(FILENAME)

    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 3.")
