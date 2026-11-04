num = 407

# To take input from the user
#num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a prime number")
else:
   # check for factors
   for i in range(2,num):
       if (num % i) == 0:
           print(num,"is not a prime number")
           print(i,"times",num//i,"is",num)
           break
   else:
       print(num,"is a prime number")


