#write a lambda function which accept one number and returns true if number is odd otherwise False.

Odd = lambda No : No % 2 != 0

No = int(input("enter a number :"))
print("number is :",Odd(No))