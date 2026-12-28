#write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

Odd = lambda No : No % 2 != 0
	
def main():
    Data = []

    no1 = int(input("Enter the number of elements :"))

    for i in range(no1):
          number = int(input("Enter number :"))
          Data.append(number)

    Fdata = list(filter(Odd,Data))
    print("After maped data :",Fdata)

if __name__ == "__main__":
	main()