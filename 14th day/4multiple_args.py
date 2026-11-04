# multiple positional args need * while multiple keyword args need **
# multiple positional args get values in tuple while multiple keyword args get
# values in dictionary.

def total(*numbers):
    print(type(numbers), numbers)
    return sum(numbers)

print(total(2,5))
print(total(2,3,4,6,7,8,9,12,145,12,1345))

def order(customer, *items):
    print(customer, 'ordered', items)

print(order('Ayush','momo', 'tea'))


def totals(*nums):
    return sum(nums)

print(totals(1,2,3))
print(totals())

def profile(**info):
    for key, value in info.items():
        print(key, value, sep=": ")

profile(name='Ram',age = 21)

def orders(item, *extras, **notes):
    print(item)
    print(extras)
    print(notes)

orders('momo', 'achar', 'sauce', spicy = True)