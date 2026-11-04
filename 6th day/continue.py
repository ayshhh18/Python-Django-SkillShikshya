for i in range(5):
    if i == 3:
        continue # Skip the rest of the loop body when i is 3
    print(i)

for i in range(5):
    if i == 3:
        print(i) # Print the value of i when it is 3
        continue
    print(i)


# use continue statement to skip the iteration if string cant be converted to int
#otherwise print the integer value of the string

strings = ['10', '20', 'abc', '30', 'xyz', '40']

for s in strings:
    try:
        num = int(s)
        print(num)
    except ValueError:
        print(f"Cannot convert '{s}' to int.")
        continue




#guess game

import random
guess = random.randint(1,100)

count=5

while count<5:
    user_input = int(input("Enter a number between 1 and 100: "))
    if user_input < 1 or user_input > 100:
        print("Please enter a number between 1 and 100.")
        continue
    if user_input < guess:
        print("Too low! Try again.")
    elif user_input > guess:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number.")
        break
    count += 1
    if count == 5:
        print(f"Sorry, you've used all your attempts. The correct number was {guess}.")