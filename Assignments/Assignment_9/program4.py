#Write a program which accepts one number and prints the cube of that number.

def Cube(No):
    return No * No * No

def main():
    print("Enter number:")
    Value = int(input())

    iRet = Cube(Value)

    print("Cube is:", iRet)

if __name__ == "__main__":
    main()