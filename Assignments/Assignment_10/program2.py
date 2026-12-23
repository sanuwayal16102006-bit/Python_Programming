#Write a program which accepts one number and prints the sum of first N natural numbers.

def SumNatural(No):
    iSum = 0

    for iCnt in range(1, No + 1):
        iSum = iSum + iCnt

    return iSum

def main():
    print("Enter number:")
    Value = int(input())

    iRet = SumNatural(Value)

    print("Sum is:", iRet)

if __name__ == "__main__":
    main()