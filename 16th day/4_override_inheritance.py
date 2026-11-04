class Animal:
    def sound(self):
        return "some sound"

class Dog(Animal):
    def sound(self):  # overrides Animal.sound()
        return "Woof"

animal = Animal()
dog = Dog()
print(animal.sound())
print(dog.sound())


class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

    def info(self):
        return f"{self.brand} has {self.wheels} wheels"


class Car(Vehicle):
    def __init__(self, brand):
        super().__init__(brand, 4)

class ElectricCar(Car):
    def __init__(self, brand, battery_kwh):
        super().__init__(brand)
        self.battery_kwh = battery_kwh


class Bike(Vehicle):
    def __init__(self, brand, has_Carrier):
        super().__init__(brand, 2)
        self.has_Carrier = has_Carrier

    def info(self):  # overrides Vehicle.info()
        if self.has_Carrier:
            return f"{super().info()}, carrier: Yes"
        else:
            return f"{super().info()}, carrier: No"


car = Car("Toyota")
electric_car = ElectricCar("Tesla", 75)
bike = Bike("Honda", True)
bike_without_carrier = Bike("Yamaha", False)
print(car.info())
print(electric_car.info())
print(bike.info())
print(bike_without_carrier.info())
