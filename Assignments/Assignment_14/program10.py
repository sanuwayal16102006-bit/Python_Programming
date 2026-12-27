#write a lambda function which accepts three numbers and returns largest number.

LargestNo = lambda a, b, c : max(a,b,c)

No1 = int(input("Enter first number :"))
No2 = int(input("Enter second number :"))
No3 = int(input("Enter third number :"))

print("Largrat number is: ", LargestNo(No1,No2,No3))