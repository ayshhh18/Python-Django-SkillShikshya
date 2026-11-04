s = {1,2}
s.add(3)
print(s)

s.update([4,5,6])
print(s)

s.discard(99)
print(s)

#s.remove(99)

s.pop()
s.pop()
s.pop()
print(s)

a = {1,2,3,4}
b = {3,4,5,6}

print(a | b)
print(a & b)
print(a-b)
print(a^b)


dedupe = [3,2,3,2,1]
result = []
result_set = set()

for items in dedupe:
    if items not in result:
        result.append(items)
        result_set.add(items)

print(result)
print(result_set)