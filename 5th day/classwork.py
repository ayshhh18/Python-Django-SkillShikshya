#print 1 to 10 with while

n = 1

while n < 11:
    print(n)
    n += 1

#countdown to 1 with while

n = 10

while n > 0:
    print(n)
    n -= 1


#print each letter with for loop

word = 'python'

for letter in word:
    print(letter)


# print even numbers 2 to 20

start = 2

for i in range(start, 21, 2):
    print(i)


# print 5 times table

n = 5

for i in range(1, 6):
    print(n * i)



# print total of nums

nums = [4,9,2]
total = 0

for num in nums:
    total += num

print(total)


for x in []:
    print(x)

for ch in 'hi':
    print(ch)

for n in [3,7,1]:
    print(n)

for c in ['a', 'b']:
    print(c)

name = 'yugan'
list = list(name)
print(list)
print(type(list))

print(''.join(list))
print(type(''.join(list)))

print(str(list))
print(type(str(list)))

print('yygan')



# using range to print table of 9

for i in range(1,11):
    print(9 * i)

#sum of 1 to 10 using for loop
sums = 0
for i in range(1, 11):
    sums += (9*i)
    print(sums)

i = 1
while i < 11:
    print(9 * i)
    i += 1 

#iterator

name = 'ayush'
iterator = iter(name)
print(iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))


name = 100 #iterator doesnt work on int and float but only on range and string and lists.
#iterator = iter(name)
print(iterator)
print(next(iterator))

num = [4,5,6]
num.insert(0,9)
print(num)