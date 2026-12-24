#write a program which accept one number and prints count of digits in that number.
#input:7521
#output: 4

num = int(input("Enter a number:"))
count = 0

while num > 0:
    count += 1
    num = num // 10

print("count of Digits: ", count)