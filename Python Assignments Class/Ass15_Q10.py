#Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers
CheckEven = lambda No: (No % 2 == 0)

def main():

    Data = []

    for i in range(5):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    FData = list(filter(CheckEven, Data))

    print("Data after Filter:", FData)

    Count = len(FData)

    print("Count of Even Numbers:", Count)


if __name__ == "__main__":
    main()