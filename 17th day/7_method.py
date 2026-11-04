class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, my name is {self.name}"

    @classmethod
    def guest(cls):
        return cls("Guest")

    @staticmethod
    def is_adult(age):
        return age >= 18

s = Student("Ayush")
print(s.greet())
print(Student.guest().name)
print(Student.is_adult(20))


