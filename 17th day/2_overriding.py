class Shape:
    def area(self):
        return 0 # or pass

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14 * self.r ** 2, 1)

class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b
        self.h = h
    def area(self):
        return 0.5 * self.b * self.h

shapes = [Rectangle(5, 10), Circle(7), Triangle(4, 6)]
for shape in shapes:
    print(f"Area of {shape.__class__.__name__}: {shape.area()}")
