import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")


def log_action(message):
    """Append a timestamped entry to log.txt in the script directory."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    needs_newline = False
    if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 0:
        with open(LOG_FILE, "rb") as existing:
            existing.seek(-1, os.SEEK_END)
            needs_newline = existing.read(1) != b"\n"
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        if needs_newline:
            log_file.write("\n")
        log_file.write(f"[{timestamp}] {message}\n")


books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
]

library_categories = set()
for book in books:
    library_categories.add(book[3])

student_wishlist = {"AI", "Cloud Computing", "Robotics", "Cybersecurity"}
log_action("Program started. Initial books: " + str(len(books)) + ", Categories: " + ", ".join(sorted(library_categories)))

print("=" * 50)
print("        LIBRARY BOOK & CATEGORY MANAGER")
print("=" * 50)

while True:
    print()
    print("Select an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")
    print()
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        print()
        print("--- Current Library Catalog (Fixed Records) ---")
        count = 1
        for book in books:
            title, author, year, category = book
            print(str(count) + '. "' + title + '" by ' + author + " (" + year + ") | Genre: " + category)
            count = count + 1
        print("Total Books:", len(books))
        log_action("Viewed cataloged books (Total: " + str(len(books)) + ")")

    elif choice == "2":
        print()
        print("--- Add New Book Record ---")
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ")
        category = input("Enter category/genre: ")
        if title and author and year and category:
            new_book = (title, author, year, category)
            books.append(new_book)
            library_categories.add(category)
            print()
            print('[SUCCESS] "' + title + '" added as an immutable catalog record.')
            print('[INFO] Category set updated with: "' + category + '"')
            log_action('Added book: "' + title + '" by ' + author + " (" + year + ") | Genre: " + category)
        else:
            print()
            print("[ERROR] All fields are required. Book not added.")
            log_action("Add book failed - missing required fields.")

    elif choice == "3":
        print()
        print("--- Unique Categories Available in Library (Set) ---")
        for category in sorted(library_categories):
            print("  - " + category)
        print("Total Unique Genres:", len(library_categories))
        log_action("Viewed unique library categories: " + ", ".join(sorted(library_categories)))

    elif choice == "4":
        print()
        print("--- Add to Student Wishlist ---")
        genre = input("Enter requested category: ")
        if genre:
            student_wishlist.add(genre)
            print('[SUCCESS] "' + genre + '" added to student wishlist.')
            log_action('Added category to student wishlist: "' + genre + '"')
        else:
            print("[ERROR] Category cannot be empty.")
            log_action("Add to student wishlist failed - empty category.")

    elif choice == "5":
        print()
        print("=" * 16 + " CATEGORY GAP ANALYSIS " + "=" * 16)
        print("Library Holdings (Set): ", sorted(library_categories))
        print("Student Wishlist (Set): ", sorted(student_wishlist))
        print("-" * 55)
        print("1. Already in Stock (Intersection &):")
        print("  ", sorted(library_categories & student_wishlist))
        print()
        print("2. Purchase Order Needed (Difference -):")
        print("  ", sorted(student_wishlist - library_categories))
        print()
        print("3. Full Combined Genre Coverage (Union |):")
        print("  ", sorted(library_categories | student_wishlist))
        print("=" * 55)
        log_action(
            "Ran category gap analysis | In Stock: "
            + ", ".join(sorted(library_categories & student_wishlist))
            + " | Needed: "
            + ", ".join(sorted(student_wishlist - library_categories))
        )

    elif choice == "6":
        print()
        print("Thank you for using the Library Manager. Goodbye!")
        log_action("Exited Library Book & Category Manager.")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 6.")
        log_action('Invalid menu choice entered: "' + choice + '"')