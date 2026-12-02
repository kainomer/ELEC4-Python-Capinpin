# Name: Capinpin, Patricia R.
# Section: IV-BSIT-A
# Activity: P6 - Recursion Toolkit
# Date: November 18, 2026

# Base case: n is 0 or 1, return 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Base case: n is 0 return 0, n is 1 return 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Base case: n is 0, return 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)

# Base case: list is empty (return False) or first item is the target (return True)
# Recursive call: search(items[1:], target)  -> same list without the first item
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)

def ask_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please type a whole number.")

print("Run by: Capinpin, Patricia R.")

while True:
    print("\n=== Recursion Toolkit ===")
    print("1. Factorial  2. Fibonacci  3. Sum 1 to n  4. Search a list  5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        n = ask_number("Enter n: ")
        print(f"{n}! =", factorial(n))
    elif choice == "2":
        n = ask_number("How many terms? ")
        print("The", n, "th Fibonacci number is:", fibonacci(n))
        print("First", n, "terms:")
        for i in range(n):          # this loop is outside the function, so it is allowed
            print(fibonacci(i), end=" ")
        print()
    elif choice == "3":
        n = ask_number("Enter n: ")
        print(f"Sum of 1 to {n} =", sum_numbers(n))
    elif choice == "4":
        raw = input("Enter numbers separated by spaces: ")
        items = raw.split()
        target = input("Number to find: ").strip()
        print("Found!" if search(items, target) else "Not found.")
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
