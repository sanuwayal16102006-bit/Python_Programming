#write a lambda function using map() which accepts list of numbers and returns a list of squre of each number.

square = lambda a : (a**2)
	
def main():
    Data = []

    no1 = int(input("Enter the number of elements :"))

    for i in range(no1):
          number = int(input("Enter number :"))
          Data.append(number)

    Mdata = list(map(square,Data))
    print("After maped data :",Mdata)

if __name__ == "__main__":
	main()