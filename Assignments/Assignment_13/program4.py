#write a program which accepts one number and prints binary equivalent.

def Binary(num):
    if num == 0:
        return "0"

    result = " "
    while num > 0:
        result = str(num % 2) + result
        num = num // 2

    return result

def main():
    num = int(input("Enter a non-negative number: "))

    if num < 0:
        print("please enter a non-negative number.")
    else:
        print("Binary equivalent:", Binary(num))

if __name__ == "__main__":
    main()