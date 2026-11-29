# Name: Capinpin, Patricia R.
# Section: IV-BSIT-A
# Activity: P1 - Student Grade Calculator
# Date: November 18, 2026

STUDENT_NAME = "Capinpin, Patricia R."   # shows my name in the screenshot

# ---------- Functions that compute (they return, they do not print) ----------

def compute_average(grades):
    return sum(grades) / len(grades)

def get_highest(grades):
    return max(grades)

def get_lowest(grades):
    return min(grades)

def get_status(grades):
    # passing average is 75
    if compute_average(grades) >= 75:
        return "Passed"
    return "Failed"

# ---------- Function for input validation ----------

def ask_grade(number):
    # keeps asking until the grade is a number from 0 to 100
    while True:
        try:
            grade = float(input(f"Enter grade {number}: "))
            if 0 <= grade <= 100:
                return grade
            print("Grade must be from 0 to 100. Try again.")
        except ValueError:
            print("That is not a number. Try again.")

# ---------- Menu ----------

def show_menu():
    print("\n=== Grade Calculator ===")
    print("1. Enter grades")
    print("2. View results")
    print("3. Exit")

print("Run by:", STUDENT_NAME)
grades = []   # global variable: the whole program can use it

while True:
    show_menu()
    choice = input("Choose (1-3): ")

    if choice == "1":
        grades = []   # start fresh each time
        try:
            count = int(input("How many grades? "))
        except ValueError:
            print("Please type a whole number.")
            continue
        for i in range(1, count + 1):
            grades.append(ask_grade(i))
        print("Grades saved.")

    elif choice == "2":
        if len(grades) == 0:
            print("No grades yet. Choose option 1 first.")
        else:
            print("Average:", round(compute_average(grades), 2))
            print("Highest:", get_highest(grades))
            print("Lowest:", get_lowest(grades))
            print("Status:", get_status(grades))

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

# Ang global variable ay ginagawa sa labas ng kahit anong function, kaya
# magagamit ito ng buong program. Sa program ko, global ang grades kasi nasa
# itaas ito at ginagamit ng main menu loop para i-store at ipakita ang results.
# Ang local variable naman ay nandiyan lang sa loob ng function kung saan ito
# ginawa. Halimbawa, ang grade at number sa loob ng ask_grade() ay nawawala na
# pagkatapos mag-return ng function. Ang mga computing function ko ay tumatanggap
# ng grades bilang parameter imbes na direktang gamitin ang global variable.