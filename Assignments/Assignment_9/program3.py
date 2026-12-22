#Write a program which accepts one number and prints the square of that number.

def Square(No):
    return No * No

def main():
    print("Enter number:")
    Value = int(input())

    iRet = Square(Value)

    print("Square is:", iRet)

if __name__ == "__main__":
    main()