class Car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color

    def move(self):
        return f'{self.brand} is moving'


car=Car('toyota','red')
car2= Car('Ford','blue')
print(car.color)
print(car2.brand)
print(Car.move(car2))
print(car.move())
