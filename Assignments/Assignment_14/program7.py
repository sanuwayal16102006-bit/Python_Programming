#write a lambda function which accepts one number and returns True if divisible by 5.

Division = lambda No : No % 5 == 0

No = int(input("Enter a number :"))
print("Answer is :",Division(No))