a = int("2000000000")
b = int("2000000000")

print(a == b)  # True: same value
print(a is b)  # False in the tested environment

a = 2000000000
b = 2000000000

print(a is b)

import sys

print(sys.version)
print(sys.executable)

number = 1.12345678901234567890123456789
print(number)