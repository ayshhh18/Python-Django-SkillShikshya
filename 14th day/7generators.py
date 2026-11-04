# function

def first_three():
    return [1,2,3]

result = first_three()
print(result)

# generators

def first_threee():
    yield 1
    yield 2
    yield 3

gen = first_threee()
print(gen)

for n in gen:
    print(n)

# generator each next() call runs generator until it reaches next yield

def countdown(n):
    print('start')
    while n > 0:
        yield n
        n -= 1
    print('Done')

gen = countdown(3)
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))