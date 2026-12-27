#write a lambda function which accept two numbers and returns maximum number.

Maximum = lambda a, b: a if a > b else b

No1 = int(input("Enter first number :"))
No2 = int(input("Enter Second number:"))

print("Maximum number is :", Maximum(No1,No2))