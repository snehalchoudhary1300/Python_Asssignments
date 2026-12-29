#Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
CheckNumber = lambda No: (No % 3 == 0 and No % 5 == 0)

def main():

    Data = []

    for i in range(5):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    FData = list(filter(CheckNumber, Data))

    print("Data after Filter:", FData)


if __name__ == "__main__":
    main()