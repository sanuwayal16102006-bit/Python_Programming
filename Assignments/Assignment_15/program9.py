# Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

Multiply = lambda a, b : a * b

def main():
    Data = []

    no1 = int(input("Enter the number of elements :"))

    for i in range(no1):
        number = int(input("Enter number :"))
        Data.append(number)

    Rdata = reduce(Multiply, Data)

    print("Product of all elements :", Rdata)

if __name__ == "__main__":
    main()