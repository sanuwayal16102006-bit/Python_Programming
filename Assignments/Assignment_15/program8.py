# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

Divisible = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Data = []

    no1 = int(input("enter the number of elements :"))

    for i in range(no1):
        number = int(input("enter number :"))
        Data.append(number)

    Fdata = list(filter(Divisible, Data))

    print("numbers divisible by 3 and 5 :", Fdata)

if __name__ == "__main__":
    main()