student_name = input("Student name: ")
score = int(input("Score: "))

if not 0 <= score <= 100:
    print("Invalid score. Enter a score between 0 and 100.")
else:
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"

    passed = score >= 60

    print(f"\nName: {student_name}")
    print(f"Score: {score}")
    print(f"Passed: {passed}")
    print(f"{student_name}, your grade is {grade}")