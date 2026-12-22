#Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1, "is greater")
    elif No2 > No1:
        print(No2, "is greater")
    else:
        print("Both numbers are equal")

def main():
    print("Enter first number:")
    No1 = int(input())

    print("Enter second number:")
    No2 = int(input())

    ChkGreater(No1, No2)

if __name__ == "__main__":
    main()