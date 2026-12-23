#Write a program which accepts one number and prints the factorial of that number.

def Factorial(No):
    iFact = 1

    for iCnt in range(1, No + 1):
        iFact = iFact * iCnt

    return iFact

def main():
    print("Enter number:")
    Value = int(input())

    iRet = Factorial(Value)

    print("Factorial is:", iRet)

if __name__ == "__main__":
    main()