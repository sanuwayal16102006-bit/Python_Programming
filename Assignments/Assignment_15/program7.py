#Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

Length = lambda name : len(name) > 5

def main():
    Data = []

    no1 = int(input("enter the number of elements :"))

    for i in range(no1):
        name = input("enter string :")
        Data.append(name)

    Fdata = list(filter(Length, Data))

    print("strings have a is length greater than 5 :", Fdata)

if __name__ == "__main__":
    main()