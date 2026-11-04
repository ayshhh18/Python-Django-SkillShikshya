list = [1,2,3,4,5]
print(id(list))

for i in range(6,6000):
    list.append(i)

print(id(list))
print(list)

