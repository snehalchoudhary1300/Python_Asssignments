#Write a lambda function which accepts two  number and returns True if number is even otherwise.
CheckEven = lambda No: No % 2 == 0

def main():

    No = int(input("Enter number: "))

    Result = CheckEven(No)

    print("Result:", Result)


if __name__ == "__main__":
    main()




