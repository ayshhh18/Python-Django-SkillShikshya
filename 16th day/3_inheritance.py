class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)  #parent sets up the common attributes
        self.subject = subject  # child adds more attributes specific to Teacher

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)  #parent sets up the common attributes
        self.grade = grade  # child adds more attributes specific to Student

t1 = Teacher("Mr. Smith", 40, "Mathematics")
s1 = Student("Alice", 16, 10)

print(f"Teacher: {t1.name}, Age: {t1.age}, Subject: {t1.subject}")
print(f"Student: {s1.name}, Age: {s1.age}, Grade: {s1.grade}")