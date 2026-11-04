def countdown(n):
    while n > 0:
        yield n
        n -= 1
    print('done')

print(list(countdown(3)))

g = countdown(2)
print(next(g))
print(next(g))
#print(next(g))

def squares(n):
    for i in range(1, n + 1):
        yield i ** 2

for number in squares(4):
    print(number)