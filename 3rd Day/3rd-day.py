a = 100
b = 20
c = 99


if a >= b and a >= c:
    greatest = a
elif b >= a and b >= c:
    greatest = b
else:
    greatest = c


if a <= b and a <= c:
    smallest = a
elif b <= a and b <= c:
    smallest = b
else:
    smallest = c

print("Greatest:", greatest)
print("Smallest:", smallest)




x=5
if x==2 or -1:
    print(True)

print(bool('false'))
print(bool(2))
print(bool(2.3))
print(bool())
print(bool(True))
print(bool(False))
print(bool(True))
print(bool(0))
print(bool(''))
print(bool(None))
print(bool('0'))
print(bool(0.0))
print(bool(-1))
print(bool(' '))