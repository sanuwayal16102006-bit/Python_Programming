#write a program which accepts one number and checks whether it is perfect number or not.
#input: 6
#output: Perfect Number

def ChkPerfect(num):
    total = 0

    for i in range(1, num // 2 + 1):
        if num % i == 0:
            total += i

    return num > 0 and total == num

def main():
    num = int(input("Enter a number: "))

    if ChkPerfect(num):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()