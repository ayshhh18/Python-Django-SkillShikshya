print(0.1+0.2)

print(0.4+0.4)

print(0.1 + 0.2 == 0.3)

print(0.4 + 0.4 == 0.8)

import math

print(math.isclose(0.1 + 0.2, 0.3))

print(True)
print(True + True)


x=43
y=x

z=43

print(id(x))
print(id(y))
print(id(z))
print(id(43))
print(id(43))
print(id(43))
print(id(43))

print(id(100000000000000000000000))
print(id(100000000000000000000000))
print(id(100000000000000000000000))
print(id(100000000000000000000000))
print(id(100000000000000000000000))
print(id(100000000000000000000000))
print(id(100000000000000000000000))


import sys

x=100
print(sys.getsizeof(x))

x=10000
print(sys.getsizeof(x))

x=100000000000
print(sys.getsizeof(x))

y=3.14
print(sys.getsizeof(y))

y=3000000000.14
print(sys.getsizeof(y))

y=3090909091029.14
print(sys.getsizeof(y))

z='hello'
print(sys.getsizeof(z))

z='hello!'
print(sys.getsizeof(z))


result = True
print(result)
print(type(result))

