#write a program which accept one number and checks whether it is palindrome or not.
#input: 121
#output: Palindrome

num = int(input("Enter a number: "))
temp = num
reverse = 0

while num > 0:
    reverse = reverse * 10 + num % 10
    num = num // 10

if temp == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")