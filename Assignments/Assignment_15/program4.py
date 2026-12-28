#write a lambda function using reduce() which accepts a list of numbers and return the addition of all elements.

from functools import reduce

Add = lambda a, b : a + b

def main():
    Data = []

    no1 = int(input("Enter the number of elements :"))

    for i in range(no1):
        number = int(input("Enter number :"))
        Data.append(number)

    Rdata = reduce(Add, Data)

    print("Addition of all elements :", Rdata)

if __name__ == "__main__":
    main()