# Name: Capinpin, Patricia R.
# Section: IV-BSIT -A
# Activity: P4 - Safe Menu Program
# Date: November 18, 2026

def divide_numbers():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a / b
    except ValueError:                 # letters instead of numbers
        print("Error: please enter numbers only.")
    except ZeroDivisionError:          # b is 0
        print("Error: you cannot divide by zero.")
    else:                              # runs only if there was no error
        print("Result:", result)
    finally:                           # always runs
        print("Division finished.")

def open_file():
    file_name = input("File name: ")
    try:
        with open(file_name, "r") as file:
            content = file.read()
    except FileNotFoundError:          # file does not exist
        print("Error: file not found.")
    else:
        print("--- File contents ---")
        print(content)
    finally:
        print("Open file finished.")

print("Run by: Capinpin, Patricia R.")

while True:
    print("\n=== Safe Menu ===")
    print("1. Divide two numbers")
    print("2. Open a file")
    print("3. Exit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        divide_numbers()
    elif choice == "2":
        open_file()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please type 1, 2, or 3.")
