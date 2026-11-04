# names = ['John', 'Alice', 'Bob', 'Eve','Charlie']
# name = input("Enter a name to search: ")
# name = name.capitalize()
# for n in names:
#     if n == name:
#         print(f"{name} found in the list.")
#         break
# else:
#     print("Name not found.")



names = ['John', 'Alice', 'Bob', 'Eve','Charlie']
name = input("Enter a name to search: ")
name = name.strip()
for n in names:
    if n.lower() == name.lower():
        print(f"{n} found in the list.")
        break
else:
    print("Name not found.")


#use break statement to exit the loop when the value 20 is found in the list
numbers = [10, 15, 20, 25, 30]

for num in numbers:
    if num == 20:
        print("Found 20")
        break
    print(num)


#use break statement to exit the loop if there is number greater thean 30 in list

nums = [10, 15, 20, 25, 30, 35, 40]

for num in nums:
    if num > 30:
        print("Number greater than 30 found.")
        break
    print(num)


#use break statement to exit the loop if list contains a string len greater than 5
strings = ['apple', 'banana', 'kiwi', 'grape', 'watermelon']

for s in strings:
    if len(s) > 5:
        print(f"String with length greater than 5 found: {s}")
        break #if we dont use break, we can get all names that has length greater than 5, but if we use break, we will get only the first name that has length greater than 5

