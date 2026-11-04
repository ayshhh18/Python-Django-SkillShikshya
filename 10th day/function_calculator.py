

def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b == 0:
        return "Error, Not divisible by 0"
    return a/b

print("Choose operation: +, -, *, /")
action = input("Enter a operation: ")

