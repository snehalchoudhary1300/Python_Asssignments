#Write a lambda function which accepts one number and returns True if divisible by 5.CheckOdd = lambda No: No % 2 != 0

CheckNumber = lambda No: No % 5 == 0

def main():

    No = int(input("Enter number: "))

    Result = CheckNumber(No)

    print("Result:", Result)


if __name__ == "__main__":
    main()

