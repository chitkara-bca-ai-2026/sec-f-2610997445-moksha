import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")


def log_action(message):
    """Append a timestamped entry to log.txt in the Lab_13 directory."""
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


inventory = ["Notebook", "Pen", "Eraser", "Ruler"]
log_action("Program started. Initial inventory: " + ", ".join(inventory))

print("=" * 40)
print("        INVENTORY CONTROL SYSTEM")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Sort Inventory")
    print("5. Exit")
    print()
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print()
        print("--- Current Inventory ---")
        for i in range(len(inventory)):
            print(str(i + 1) + ". " + inventory[i])
        log_action("Viewed inventory: " + ", ".join(inventory))
    elif choice == "2":
        item = input("Enter item name to add: ")
        inventory.append(item)
        print('[SUCCESS] "' + item + '" added to inventory.')
        log_action('Added item: "' + item + '"')
    elif choice == "3":
        item = input("Enter item name to remove: ")
        if item in inventory:
            inventory.remove(item)
            print('[SUCCESS] "' + item + '" removed from inventory.')
            log_action('Removed item: "' + item + '"')
        else:
            print('[ERROR] "' + item + '" not found in inventory.')
            log_action('Remove failed - item not found: "' + item + '"')
    elif choice == "4":
        inventory.sort()
        print()
        print("[SUCCESS] Inventory sorted alphabetically.")
        print("Updated Inventory:")
        for i in range(len(inventory)):
            print(str(i + 1) + ". " + inventory[i])
        log_action("Sorted inventory alphabetically: " + ", ".join(inventory))
    elif choice == "5":
        print()
        print("Thank you for using Inventory Control System. Goodbye!")
        log_action("Exited Inventory Control System.")
        break
    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 5.")
        log_action('Invalid menu choice entered: "' + choice + '"')