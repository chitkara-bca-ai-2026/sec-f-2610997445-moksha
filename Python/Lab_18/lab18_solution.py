import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")


def log_action(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] {message}\n")


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


log_action("Program started.")
print("=" * 40)
print("     MATHEMATICS LEARNING TOOL")
print("=" * 40)

while True:
    print()
    print("Select an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")
    print()
    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        n = int(input("Enter a non-negative integer: "))
        if n < 0:
            print("[ERROR] Number must be non-negative.")
            log_action("Factorial failed - negative number entered: " + str(n))
        else:
            result = factorial(n)
            print("[RESULT] Factorial of", n, "=", result)
            log_action("Calculated factorial of " + str(n) + " = " + str(result))

    elif choice == "2":
        terms = int(input("Enter number of terms: "))
        if terms <= 0:
            print("[ERROR] Number of terms must be greater than 0.")
            log_action("Fibonacci failed - invalid number of terms: " + str(terms))
        else:
            series = []
            for i in range(terms):
                series.append(fibonacci(i))
            print("[RESULT] Fibonacci Series:", series)
            log_action("Generated Fibonacci series (" + str(terms) + " terms): " + str(series))

    elif choice == "3":
        print()
        print("Thank you for using the Mathematics Learning Tool. Goodbye!")
        log_action("Exited Mathematics Learning Tool.")
        break

    else:
        print("[ERROR] Invalid choice! Please enter a number from 1 to 3.")
        log_action('Invalid menu choice entered: "' + choice + '"')