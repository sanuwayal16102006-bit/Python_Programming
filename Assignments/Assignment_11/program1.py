#write a program which accept one number and check whether it is prime or not.
#input :11
#output:Prime Number

num = int(input("Enter a number:"))
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")