# using recursive function, find sum of n natural numbers

def print_natural_numbers(n):
    if n < 1:
        return
        
    print_natural_numbers(n - 1)
    print(n)
    

print_natural_numbers(10)


#using recursive function, do fibonacci series 

def fibonacci_series(n):
    if n <= 1:
        return n
    else:
        return fibonacci_series(n-1) + fibonacci_series(n-2)

n_terms = 10

if n_terms <= 0:
    print("Please enter positive integer.")

else:
    print(f"Fibonacci sequence ({n_terms})")
    for i in range(n_terms):
        print(fibonacci_series(i), end = ' ')



#bad recursion

def bad_recursion(n):
    return bad_recursion(n-1)


print(bad_recursion(10))
