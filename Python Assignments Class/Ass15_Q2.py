#Write a lambda function using filter() which accepts a list of numbers and returns a list of even  number
ChkEven = lambda No:(No%2==0)
def main():
    print("enter numbers:")
    Data = list(map(int,input().split()))

    print("Input data:",Data)
    Fdata = list(filter(ChkEven,Data))
    print("Data after filter:",Fdata)

if __name__ == "__main__":
    main()
    