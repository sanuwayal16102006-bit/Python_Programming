#Write a program which accepts one number and prints all even numbers till that number.

def DisplayEven(No):
    for iCnt in range(2, No + 1, 2):
        print(iCnt, end=" ")

def main():
    print("Enter number:")
    Value = int(input())

    DisplayEven(Value)

if __name__ == "__main__":
    main()