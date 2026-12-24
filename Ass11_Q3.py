#WAP wwhich accepts one number and prints sum of digits
def SumDigits(No):
    Sum = 0
    while No != 0:
        digit = No % 10
        Sum = Sum + digit
        No = No // 10
    print("Sum of digits is:", Sum)

    
def main():
    No = int(input("Enter Number:"))
    SumDigits(No)

if __name__ == "__main__":
    main()