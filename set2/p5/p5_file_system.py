# Name: Capinpin, Patricia R.
# Section: IV-BSIT-A
# Activity: P5 - Student Information File System
# Date: November 18, 2026

FILE_NAME = "students.txt"
students = []    # list of dictionaries, one dictionary per student

def load_students():
    # read the file when the program starts
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if line != "":
                    parts = line.split("|")   # id|name|section|average
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "section": parts[2],
                        "average": parts[3]
                    })
        print("Loaded", len(students), "record(s).")
    except FileNotFoundError:
        print("No students.txt yet. Starting with an empty list.")

def save_all_students():
    # rewrite the whole file (used after updating)
    with open(FILE_NAME, "w") as file:
        for s in students:
            file.write(f"{s['id']}|{s['name']}|{s['section']}|{s['average']}\n")

def ask_average():
    while True:
        try:
            average = float(input("General average (0-100): "))
            if 0 <= average <= 100:
                return average
            print("Average must be from 0 to 100.")
        except ValueError:
            print("Please type a number, not letters.")

def find_student(student_id):
    for s in students:
        if s["id"] == student_id:
            return s
    return None

def add_student():
    student_id = input("Student ID: ").strip()
    if find_student(student_id) is not None:
        print("That ID already exists.")
        return
    name = input("Full name: ").strip()
    section = input("Course/Section: ").strip()
    average = ask_average()

    record = {"id": student_id, "name": name, "section": section, "average": str(average)}
    students.append(record)

    # "a" means append: add one line at the end of the file
    with open(FILE_NAME, "a") as file:
        file.write(f"{student_id}|{name}|{section}|{average}\n")
    print("Student saved.")

def display_students():
    if len(students) == 0:
        print("No records yet.")
        return
    for s in students:
        print(f"{s['id']} | {s['name']} | {s['section']} | {s['average']}")

def search_student():
    student_id = input("Enter ID to search: ").strip()
    s = find_student(student_id)
    if s is None:
        print("Student not found.")
    else:
        print(f"{s['id']} | {s['name']} | {s['section']} | {s['average']}")

def update_student():
    student_id = input("Enter ID to update: ").strip()
    s = find_student(student_id)
    if s is None:
        print("Student not found.")
        return
    print("Press Enter to keep the old value.")
    new_name = input(f"Name ({s['name']}): ").strip()
    new_section = input(f"Section ({s['section']}): ").strip()
    new_average = input(f"Average ({s['average']}): ").strip()

    if new_name != "":
        s["name"] = new_name
    if new_section != "":
        s["section"] = new_section
    if new_average != "":
        try:
            value = float(new_average)
            if 0 <= value <= 100:
                s["average"] = str(value)
            else:
                print("Average must be 0-100. Old average kept.")
        except ValueError:
            print("Not a number. Old average kept.")

    save_all_students()
    print("Student updated.")

print("Run by: Capinpin, Patricia R.")
load_students()

while True:
    print("\n=== Student File System ===")
    print("1. Add  2. Display all  3. Search by ID  4. Update  5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
