#WAP which accepts 2 numbers and prints addition ,substraction  multiplicationa nd division 
def Arithmatic(No1,No2):
    print(No1+No2 ,"is Addition")
    print(No1 - No2 ,"is Subtraction")
    print(No1*No2,"is Multiplication")
    print(No1/No2,"is division")   #not able to give 0 as number error will occour


def main():
    No1 = int(input("Enter first no:"))
    No2 = int(input("Enter Second no:"))
    Arithmatic(No1 , No2)


if __name__ == "__main__":
    main()