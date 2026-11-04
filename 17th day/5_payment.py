class Payment:
    def pay(self, amount):
        return f"Payment of {amount} has been made."

class Esewa(Payment):
    def pay(self, amount):
        return f"Payment of {amount} has been made through esewa."

    def __str__(self):
        return "Esewa"

class Khalti(Payment):
    def pay(self, amount):
        return f"Payment of {amount} has been made through khalti."
    
    def __str__(self):
        return "Khalti"

class Cash(Payment):
    def pay(self, amount):
        return f"Payment of {amount} has been made through cash."

    def __str__(self):
        return "Cash"

payment_methods = [Esewa(), Khalti(), Cash()]

for t in payment_methods:
    print(t.pay(2000))
    print(t)
