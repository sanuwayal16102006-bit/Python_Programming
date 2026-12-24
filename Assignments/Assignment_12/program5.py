#write a program which accepts one number and prints that many numbers in reverse order.
#input: 5
#output: 5 4 3 2 1

num = int(input("Enter a numder: "))

for i in range(num, 0, -1):
    print(i, end=" ")