def apply_thrice(func, value):
    return func(func(func(value)))

def multiply_three(n):
    return n * 3

print(apply_thrice(multiply_three, 12))

