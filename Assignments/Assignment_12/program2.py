#write a program which accepts one numbers and prints its factors.
#input;12
#output: 1 2 3 4 6 12

num = int(input("Enter a number:"))

for i in range(1, num + 1):
    if num % i == 0:
        print(i,end="")
