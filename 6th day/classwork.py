# # print sum of 1 to n

# n = int(input("Enter a number: "))

# total = 0
# for i in range(1,n+1):
#     total += i

# print(f"Sum of 1 to {n} is: {total}")



# #print word backwards

# word = input("Enter a word: ")

# for i in range(len(word)-1,-1,-1):
#     print(word[i], end='') #putting end='' will print the letters in the same line, otherwise it will print each letter in a new line


# # How many vowels in a word

# text = input("Enter a word: ")
# vowels = 'aeiouAEIOU'

# count = 0

# for char in text:
#     if char in vowels:
#         count += 1

# print(f"Number of vowels: {count}")


# #Factorial of n

# n = int(input("Enter a non-negative integer: "))
# factorial = 1

# if n<0:
#     print("factorial is not defined.")
# else:
#     for i in range(1, n+1):
#         factorial *= i

#     print(f"Factorial of {n} is {factorial}")    



#ask until it is django123


# while True:
#     pw = input("Enter a password: ") 
#     if pw == 'django123':
#         print('correct password.')
#         break
#     else:
#         print("Please repeat.")


# largest, no max

# nums = [8,3,12,5]

# for num in nums:
#     if num == max(nums):
#         print(num)
#         break


nums = [8, 3, 12, 5]
largest = nums[0]

for num in nums:
    if num > largest:
        largest = num

print(largest)






    