# Name: Capinpin, Patricia R.
# Section: IV-BSIT -A
# Activity: P2 - student_utils module
# Date: November 18, 2026

# This is my own module. p2_main.py imports it.

def compute_average(grades):
    return sum(grades) / len(grades)

def get_highest(grades):
    return max(grades)

def get_lowest(grades):
    return min(grades)

def get_status(grades):
    if compute_average(grades) >= 75:
        return "Passed"
    return "Failed"

# This runs only if I run student_utils.py directly, not when it is imported.
if __name__ == "__main__":
    print("Testing:", compute_average([80, 90]))
