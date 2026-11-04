def add(a,b):
    return a+b

add(1,3)


def greet(name):
    return f"Hello, {name}"

print(greet('Ayush'))

def square(n):
    return n * n

print(square(5))


def is_even(a):
    return a%2 == 0

print(is_even(5))


def area(l,w):
    return l * w

print(area(5,10))

def biggest(b,c,d):
    if b >= c and b >= d:
        return b
    elif c >= d:
        return c
    else:
        return d

print(biggest(4,6,6))

count = 0 
def increment():
    global count
    count+=1

increment()
print(count)

# #Task
# Store a global rate: VAT = 0.13
# Return price × qty from subtotal(price, qty)
# Return the amount plus VAT from add_vat(amount)
# Read price and quantity with int(input())
# Bonus: send back both with return vat, total

VAT = 0.13

def subtotal(price, quantity):
    return price * quantity

def add_vat(amount):
    vat = amount * VAT
    total = amount + vat
    return vat, total

price = int(input("Enter price: "))
quantity = int(input("Enter quantity: "))

sub = subtotal(price, quantity)
vat, total = add_vat(sub)

print(f"Subtotal: {sub:.2f}")
print(f"Vat Amount: {vat:.2f}")
print(f"Total with Vat: {total:.2f}")











    

