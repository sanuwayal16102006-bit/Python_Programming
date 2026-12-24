#write a program which accepts one number and prints that many numbers string from 1.
#input: 5
#output: 1 2 3 4 5

num = int(input("Enter a number:"))

for i in range(1, num + 1):
    print(i, end=" ")