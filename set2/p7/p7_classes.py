# Name: Capinpin, Patricia R.
# Section: IV-BSIT-A
# Activity: P7 - Student Management System with Classes
# Date: November 18, 2026

class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"Subject: {self.code} - {self.title}")


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0            # private: __ in front of the name
        self.set_grade(grade)       # use the method so the grade is checked

    def get_grade(self):            # method to READ the private grade
        return self.__grade

    def set_grade(self, new_grade): # method to CHANGE the private grade
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print("Invalid grade! Must be 0 to 100. Grade not changed.")
        return False

    def update_name(self, new_name):
        self.name = new_name

    def display_info(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Grade: {self.__grade}")


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject        # a Section has a Subject
        self.students = []            # a Section holds many Student objects

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection {self.section_name}")
        self.subject.display()
        for student in self.students:
            student.display_info()


print("Run by: Capinpin, Patricia R.")

subject = Subject("ELEC 4", "Python Programming")
section = Section("IV-BSIT A", subject)

s1 = Student(1, "Ana Reyes", 90)
s2 = Student(2, "Ben Santos", 78)
s3 = Student(3, "Carla Lim", 85)

section.add_student(s1)
section.add_student(s2)
section.add_student(s3)

print("\n--- Before update ---")
section.list_students()

# update one student
s2.update_name("Benjamin Santos")
s2.set_grade(88)       # valid
s2.set_grade(150)      # invalid -> rejected

print("\n--- After update ---")
section.list_students()
print("\nBen's grade using get_grade():", s2.get_grade())
