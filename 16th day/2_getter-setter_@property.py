class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price  # Private attribute

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Invalid price. Price must be positive.")

    @property
    def price_with_vat(self):
        return round(self.__price * 1.13, 2)

    @property
    def discounted_price(self): #limited to 0-50%
        return round(self.__price * 0.9, 2)  # 10% discount

p = Product("Laptop", 80000)
p.price = 90000
print(p.price)  # Accessing the price using the getter
print(p.discounted_price)  # Accessing the discounted price using the getter

print(p.price_with_vat)  # Accessing the price with VAT using the getter

p.price = -10

#p.price_with_vat = 5


