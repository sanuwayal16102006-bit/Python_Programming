#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

Even = lambda No : No % 2 == 0

def main():
    Data = []

    no1 = int(input("Enter the number of elements :"))

    for i in range(no1):
        number = int(input("Enter number :"))
        Data.append(number)

    Fdata = list(filter(Even, Data))

    print("Count of even numbers :", len(Fdata))

if __name__ == "__main__":
    main()