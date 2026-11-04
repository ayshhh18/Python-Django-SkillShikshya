class Duck:
    def quack(self):
        return "Quack"

class Person:
    def quack(self):
        return "I say quack"

class Robot:
    def quack(self):
        return "Quack.exe"

def make_it_quack(thing):
    return thing.quack()

for t in (Duck(), Person(), Robot()):
    print(make_it_quack(t))

# print(make_it_quack(42)) # int cant be used because it does not have a quack() method

# overriding built-in types polymorphism
class Fakeint(int):
    # def __init__(self, value):
    #     self.value = value

    def __add__(self, other):
        return Fakeint(self - other)
    
a = Fakeint(10.5)
print(a + 3)