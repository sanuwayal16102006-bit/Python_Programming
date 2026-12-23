#Write a program which accepts one number and prints all odd numbers till that number.

def DisplayOdd(No):
    for iCnt in range(1, No + 1, 2):
        print(iCnt, end=" ")

def main():
    print("Enter number:")
    Value = int(input())

    DisplayOdd(Value)

if __name__ == "__main__":
    main()