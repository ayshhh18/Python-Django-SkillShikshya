tuple = (1,2,3)

print(tuple)
print(id(tuple))

tuple += (5,6)
print(tuple)
print(id(tuple))

tuple = list(tuple)
print(tuple)

print(id(tuple))



smallest_tuple = (1)
print(type(smallest_tuple))

smallest_tuple = (1,)
print(type(smallest_tuple))

a,b = (10,20)
print(a,b)

a,b,c = (10,20)
print(a,b)

