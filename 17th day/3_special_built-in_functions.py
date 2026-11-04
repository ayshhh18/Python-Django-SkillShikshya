class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __sub__(self, other):
        return Money(self.amount - other.amount)

    def __mul__(self, other):
        return Money(self.amount * other.amount)

    def __truediv__(self, other):
        return Money(self.amount / other.amount)

total = Money(100) + Money(50)
print(total.amount)

total = Money(100) - Money(50)
print(total.amount)

total = Money(50) * Money(40)
print(total.amount)

total = Money(100) / Money(50)
print(total.amount)