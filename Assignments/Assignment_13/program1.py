#write a program which accepts length and width of rectangle and prints area.

def Area(length, width):
    return length * width

def main():
    length = float(input("enter length: "))
    width = float(input("Enter width: "))

    print("Area of rectangle:", Area(length, width))

if __name__ == "__main__":
    main()