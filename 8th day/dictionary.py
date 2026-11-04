result = {
    'John': [85,90,78],
    'Alice': [92, 88, 95],
    'Bob': [75, 80, 82]
}

#classwork use membership operator to check if 'alice' is in dictionary or not
#classwork create a new dictionary with same keys but with average of marks as values
#classwork arrange the values in ascending order and print


if 'alice' in result:
    print("Yes, alice is present in the dictionary.")

# Create a dictionary containing average marks
average_result = {}

for student in result:
    marks = result[student]

    # Arrange each student's marks in ascending order
    marks.sort()
    print(student, marks)

    # Calculate average
    average = sum(marks) / len(marks)
    average_result[student] = average

print("Average marks:", average_result)