#Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

Maximum = lambda a, b : a if a > b else b

def main():
    Data = []

    no1 = int(input("Enter the number of elements :"))

    for i in range(no1):
        number = int(input("Enter number :"))
        Data.append(number)

    Rdata = reduce(Maximum, Data)

    print("Maximum element :", Rdata)

if __name__ == "__main__":
    main()