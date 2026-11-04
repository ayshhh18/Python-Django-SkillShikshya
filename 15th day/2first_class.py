class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def introduce(self):
        return f"Hi, I'm {self.name}"

s1 = Student("Ayush", 10)
s2 = Student("Divyani", 12)

print(s1.introduce())