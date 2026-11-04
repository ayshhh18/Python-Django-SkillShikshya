#lists are mutable, meaning we can change their content without changing their identity.

example_list = [1,2,3,4,5, 'ram', 5.5, True, False]
print(id(example_list)) 

print(type(example_list))
print(example_list[0])  # Output: 1

example_list[5] = 'shyam'  # Modifying the value at index 5
print(example_list)
print(id(example_list))  # The id remains the same, indicating the list is mutable


example_list.append(False) # Adding a new value to the end of the list
print(example_list)
print(id(example_list))  # The id remains the same, indicating the list is mutable


#integers, strings, and tuples are immutable, meaning we cannot change their content without changing their identity.
integer_value = 10
print(id(integer_value))  # Output: id of the integer value

integer_value = 20
print(id(integer_value))  # Output: id of the new integer value (different from the previous one)


#strings are immutable
string_value = "Hello"
print(id(string_value))  # Output: id of the string value

string_value = "World"
print(id(string_value))  # Output: id of the new string value (different from the previous one)

#booleans are immutable
boolean_value = True
print(id(boolean_value))  # Output: id of the boolean value

boolean_value = False
print(id(boolean_value))  # Output: id of the new boolean value (different from the previous one)