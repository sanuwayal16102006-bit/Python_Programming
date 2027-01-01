#Write a program which accept name from user and display length of its name. 
    #Input : Marvellous Output : 10 

def Strlen(Name):
    return len(Name)

def main():
    Name = input("Enter your name : ")

    Ret = Strlen(Name)

    print("Length of name is :", Ret)

if __name__ == "__main__":
    main()