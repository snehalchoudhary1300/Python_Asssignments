def ReverseNumber(No):
    Rev = 0
    while No != 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10
    return Rev


def main():
    No = int(input("Enter a number: "))
    Result = ReverseNumber(No)
    print("Reverse of", No, "is:", Result)


if __name__ == "__main__":
    main()