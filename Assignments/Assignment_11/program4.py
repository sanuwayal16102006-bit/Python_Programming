#write a program which accepts one number and prints reverse of that number.
#input: 123
#output:321

num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    reverse = reverse * 10 + num % 10
    num = num // 10

print(reverse)