# Name: Capinpin, Patricia R.
# Section: IV-BSIT -A
# Activity: P3 - Student Record Manager
# Date: November 18, 2026

students = []       # LIST: keeps the names so I can sort and number them
lowered = set()     # SET: lowercase names, used to check duplicates fast

def add_student(name):
    name = name.strip()
    if name == "":
        print("Name cannot be empty.")
    elif name.lower() in lowered:       # juan cruz == Juan Cruz
        print(name, "already exists. Not added.")
    else:
        students.append(name.title())
        lowered.add(name.lower())
        print(name.title(), "was added.")

def remove_student(name):
    key = name.strip().lower()
    if key not in lowered:
        print("Student not found.")
        return
    for student in students:
        if student.lower() == key:
            students.remove(student)
            break
    lowered.remove(key)
    print("Student removed.")

def search_student(keyword):
    keyword = keyword.strip().lower()
    found = []
    for student in students:
        if keyword in student.lower():   # partial match
            found.append(student)
    if len(found) == 0:
        print("No match found.")
    else:
        print("Found:")
        for student in found:
            print("-", student)

def display_students():
    if len(students) == 0:
        print("No students yet.")
        return
    number = 1
    for student in sorted(students):     # alphabetical order
        print(f"{number}. {student}")
        number += 1
    print("Total:", len(students))

print("Run by: Capinpin, Patricia R.")

while True:
    print("\n=== Student Record Manager ===")
    print("1. Add  2. Remove  3. Search  4. Display all  5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_student(input("Name to add: "))
    elif choice == "2":
        remove_student(input("Name to remove: "))
    elif choice == "3":
        search_student(input("Search for: "))
    elif choice == "4":
        display_students()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")

        
# Ang list ay may order, puwedeng may duplicate, at puwedeng i-sort o kunin
# gamit ang index. Ang set naman ay walang order at hindi tumatanggap ng
# duplicate, pero napakabilis nitong mag-check kung may laman na. Ginamit ko
# ang students list para i-store ang mga pangalan, para ma-sort ko nang
# alphabetical at malagyan ng numero kapag dini-display. Ginamit ko naman ang
# lowered set para sa lowercase na bersyon ng pangalan, para mabilis malaman
# kung duplicate at pareho ang turing sa "Juan Cruz" at "juan cruz".
