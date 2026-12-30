import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "log.txt")
NOTES_FILE = os.path.join(BASE_DIR, "notes.txt")


def log_action(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] {message}\n")


def write_notes(filename, content):
    with open(filename, "w") as file:
        file.write(content)
    print("[SUCCESS] Notes successfully saved to '" + os.path.basename(filename) + "'.")


def read_notes(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return file.read()
    return "No notes file exists yet."


log_action("Program started.")
print("=" * 40)
print("      STUDENT NOTES MANAGEMENT SYSTEM")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        notes = input("Enter notes to save: ")
        write_notes(NOTES_FILE, notes)
        log_action("Saved notes to notes.txt (" + str(len(notes)) + " characters)")

    elif choice == "2":
        print("--- Notes Content (notes.txt) ---")
        exists = os.path.exists(NOTES_FILE)
        print(read_notes(NOTES_FILE))
        if exists:
            log_action("Viewed saved notes from notes.txt")
        else:
            log_action("Viewed saved notes - notes.txt does not exist yet")

    elif choice == "3":
        print("Thank you for using the Notes Management System. Goodbye!")
        log_action("Exited Student Notes Management System.")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 3.")
        log_action('Invalid menu choice entered: "' + choice + '"')