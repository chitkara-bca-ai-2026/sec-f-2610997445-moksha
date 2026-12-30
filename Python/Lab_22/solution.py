import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "report.txt")


def search_keyword(filename, keyword):
    if not os.path.exists(filename):
        print("[ERROR] File '" + os.path.basename(filename) + "' not found.")
        return
    if keyword == "":
        print("[ERROR] Keyword cannot be empty.")
        return
    total_matches = 0
    found_any = False
    print("--- Search Results for '" + keyword + "' ---")
    with open(filename, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            if keyword.lower() in line.lower():
                count = line.lower().count(keyword.lower())
                total_matches += count
                found_any = True
                label = "match" if count == 1 else "matches"
                print("Line " + str(line_num) + " (" + str(count) + " " + label + "): " + line.rstrip("\n"))
    print()
    if found_any:
        print("[FOUND] Total occurrences of '" + keyword + "': " + str(total_matches))
    else:
        print("[NOT FOUND] No occurrences of '" + keyword + "' found.")


def display_document(filename):
    if not os.path.exists(filename):
        print("[ERROR] File '" + os.path.basename(filename) + "' not found.")
        return
    print("--- Full Report Document (" + os.path.basename(filename) + ") ---")
    with open(filename, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            print(str(line_num) + " | " + line.rstrip("\n"))


print("=" * 40)
print("         KEYWORD SEARCH UTILITY")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        keyword = input("Enter keyword to search: ")
        search_keyword(FILENAME, keyword)

    elif choice == "2":
        display_document(FILENAME)

    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 3.")
