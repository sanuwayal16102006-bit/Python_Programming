#write a lambda function which accept two numbers and returns minimum number.

Minimum = lambda a, b : a if a < b else b

No1 = int(input("Enter first number :"))
No2 = int(input("Enter Second number:"))

print("Minimum number is :", Minimum(No1,No2))

