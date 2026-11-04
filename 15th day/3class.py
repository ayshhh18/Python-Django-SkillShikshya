class Student:
    def __init__(self,name):
        self.name = name
        self.marks = []

    def add_mark(self,mark):
        self.marks.append(mark)

    def average(self):
        return sum(self.marks) / len(self.marks)

s1 = Student('Ayush')
print()