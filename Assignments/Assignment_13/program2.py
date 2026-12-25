#write a program which accepts radius of circle and prints area of circle.

import math

def Area(radius):
    return math.pi * radius ** 2

def main():
    radius = float(input("Enter radius:"))
    print("Area of circle:", Area(radius))

if __name__ == "__main__":
    main()