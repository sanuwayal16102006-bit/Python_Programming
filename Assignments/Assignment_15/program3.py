#write a lambda function using filter() which accepts list of numbers and returns a list of even numbers.

Even = lambda No : No %2 == 0

def main():
    Data = []

    No = int(input("Enter the number of elements:"))

    for i in range(No):
        number = int(input("Enter the number:"))
        Data.append(number)

    Fdata = list(filter(Even,Data))
    print("After Filter data :",Fdata)

if __name__ == "__main__":
    main()