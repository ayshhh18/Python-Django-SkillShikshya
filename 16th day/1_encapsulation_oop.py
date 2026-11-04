class Student:
    def __init__(self, name, _roll_no, marks):
        self.name = name
        self._roll_no = _roll_no
        self.__marks = marks

    def add_mark(self, mark):
        if mark > 0 and mark < 100:
            self.__marks.append(mark)
            return self.__marks
        else:
            return "Invalid marks"

    def average(self):
        return sum(self.__marks) / len(self.__marks) if len(self.__marks) > 0 else "Invalid marks"


s = Student('Anita', 21, [])
s.add_mark(85)
s.add_mark(90)

#s.add_mark(105) # Invalid marks

print(s.average())

print(s._roll_no)  # Accessing the protected attribute directly

#print(s.__marks) # This will raise an AttributeError since __marks is private

print(s._Student__marks)  # Accessing the private attribute using name mangling