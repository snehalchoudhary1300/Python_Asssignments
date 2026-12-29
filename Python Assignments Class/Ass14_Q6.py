#Write a lambda function which accepts one number and returns True if the number is odd, otherwise False.
CheckOdd = lambda No: No % 2 != 0

def main():

    No = int(input("Enter number: "))

    Result = CheckOdd(No)

    print("Result:", Result)


if __name__ == "__main__":
    main()


