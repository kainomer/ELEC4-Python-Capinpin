# Name: Capinpin, Patricia R.
# Section: IV-BSIT-A
# Activity: P2 - Main program using student_utils
# Date: November 18, 2026

import student_utils                      # import style 1: import the whole module
from student_utils import get_status      # import style 2: import one name only
from datetime import datetime             # built-in module

print("Run by: Capinpin, Patricia R.")

grades = []

# keep asking until a valid whole number above 0 is entered
while True:
    try:
        count = int(input("How many grades? "))
        if count > 0:
            break
        print("Please enter at least 1.")
    except ValueError:
        print("Please type a whole number.")

# keep asking until each grade is a number from 0 to 100
for i in range(1, count + 1):
    while True:
        try:
            grade = float(input(f"Enter grade {i}: "))
            if 0 <= grade <= 100:
                grades.append(grade)
                break
            print("Grade must be from 0 to 100. Try again.")
        except ValueError:
            print("That is not a number. Try again.")

# style 1 needs the module name in front
print("Average:", round(student_utils.compute_average(grades), 2))
print("Highest:", student_utils.get_highest(grades))
print("Lowest:", student_utils.get_lowest(grades))

# style 2 does not need the module name
print("Status:", get_status(grades))

# built-in module: show when the report was made
now = datetime.now()
print("Report generated on:", now.strftime("%B %d, %Y %I:%M %p"))