list = [1,2,3,4,5]

print(list[::-1])


#membership operators

fruits = [10,20,30,40]

if 20 in fruits:
    print('present')

else:
    print('absent')


colors = ['red']
colors.append('green')
print(colors)


nums = [5,8,2,9]
print(nums[0])
print(nums[-1])


print(nums[1:3])


pets = ['cat' , 'dog']
if 'dog' in pets:
    print(True)
else:
    print(False)


email = input("Enter your email: ")

if '@' in email:
    print("Valid email")
else:
    print("Invalid email")


nums = [7,3,9]
nums.sort()
print(nums)

print(len(nums))