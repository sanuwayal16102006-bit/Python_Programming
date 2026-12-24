#write a program which accept one number and prints sum of digits.
#input: 123
#output: 6

num = int(input("Enter a Number:"))
total = 0

while num > 0:
    total += num % 10
    num = num // 10

print(total)