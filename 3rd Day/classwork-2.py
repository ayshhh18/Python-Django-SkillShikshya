n = int(input("Enter a number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")



n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")



age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")
elif age < 13:
    print("Child")
elif age <= 19:
    print("Teen")
else:
    print("Adult")


a, b = 8, 3

if a > b:
    print(f"The larger number is {a}")
elif b > a:
    print(f"The larger number is {b}")
else:
    print("Both numbers are equal")



pw = input("Enter the password: ")

if pw == "django123":
    print("Welcome")
else:
    print("Incorrect password")


year = int(input("Enter a year: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")

