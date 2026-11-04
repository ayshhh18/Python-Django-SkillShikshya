# Runs 3 times, counting from 0 to 2
for i in range(3):
    print(i)


# cube and add it to new list

random = [1,2,3,4,5]
cubes = []

for i in random:
    cubes.append(i**3)

print(cubes)

#cube and update it to same list

random = [1, 2, 3, 4, 5]

for i in range(len(random)):
    random[i] = random[i] ** 3

print(random)

