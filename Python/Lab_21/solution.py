import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "document.txt")


def get_document_statistics(filename):
    if not os.path.exists(filename):
        return None
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    lines = content.splitlines()
    line_count = len(lines)
    word_count = len(content.split())
    char_count = len(content)
    return (line_count, word_count, char_count)


def display_document(filename):
    if not os.path.exists(filename):
        print("[ERROR] File '" + os.path.basename(filename) + "' not found.")
        return
    print("--- Document Preview (" + os.path.basename(filename) + ") ---")
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    if len(lines) == 0:
        print("Document is empty.")
        return
    for i, line in enumerate(lines, start=1):
        print(str(i) + " | " + line.rstrip("\n"))


print("=" * 40)
print("     DOCUMENT STATISTICS ANALYZER")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        stats = get_document_statistics(FILENAME)
        if stats is None:
            print("[ERROR] File '" + os.path.basename(FILENAME) + "' not found.")
        else:
            line_count, word_count, char_count = stats
            print("-" * 15 + " DOCUMENT REPORT " + "-" * 15)
            print("Target File      : " + os.path.basename(FILENAME))
            print("Total Lines      : " + str(line_count))
            print("Total Words      : " + str(word_count))
            print("Total Characters : " + str(char_count))
            print("-" * 47)

    elif choice == "2":
        display_document(FILENAME)

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 3.")
