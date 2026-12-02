# Name: Capinpin, Patricia R.
# Section: IV-BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: November 18, 2026

class Person:                         # parent class
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}, {self.age} years old.")


class Student(Person):                # child class
    def __init__(self, name, age, course):
        super().__init__(name, age)   # call the parent's __init__
        self.course = course          # new attribute only for Student

    def introduce(self):              # override
        print(f"Hi, I am {self.name}, a {self.course} student.")


class Teacher(Person):                # child class
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject        # new attribute only for Teacher

    def introduce(self):              # override
        print(f"Good day! I am {self.name}. I teach {self.subject}.")


print("Run by: Capinpin, Patricia R.")

# polymorphism: different objects in one list, same method call
people = [
    Person("Mark Dela Cruz", 40),
    Student("Ana Reyes", 21, "BSIT"),
    Teacher("Carl Ferrer", 30, "Python Programming"),
]

for person in people:
    person.introduce()    # each object runs its own version

# Paliwanag:
# Ipinapakita ng programang ito ang inheritance dahil ang Student at Teacher
# ay nagmamana mula sa parent class na Person, kaya mayroon na silang name at age.
# Ginagamit nila ang super().__init__() para tawagin ang __init__ ng Person,
# at nagdadagdag lang sila ng sariling attribute tulad ng course at subject.
# Ipinapakita naman ang polymorphism dahil iisang introduce() ang tinatawag sa loop,
# pero magkakaiba ang output dahil bawat class ay may sariling override ng introduce().
