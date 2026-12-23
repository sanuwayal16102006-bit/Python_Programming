#Write a program which accepts one number and prints the multiplication table of that number.

def DisplayTable(No):
    for iCnt in range(1, 11):
        print(No * iCnt, end=" ")

def main():
    print("Enter number:")
    Value = int(input())

    DisplayTable(Value)

if __name__ == "__main__":
    main()