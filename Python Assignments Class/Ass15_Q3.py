#write a lambda function  using reduce which accepts list of numbers and return a list of off number
ChkOdd = lambda No:(No %2!=0)

def main():
    print("Enter numbers:")
    Data = list(map(int,input().split()))

    print("Input Data:",Data)
    FData = list(filter(ChkOdd,Data))
    print("Data after filter:",FData)

if __name__ == "__main__":
    main()