#WAp a program which accepts one number and prints count of digits in that number
def CountDigits(No):
    count = 0
    while No != 0:
        No = No // 10
        count = count + 1
    return count

def main():
    No = int(input("Enter a number:"))
    result = CountDigits(No)
    print("Count of digits in", No, "is:", result)

if __name__ == "__main__":
    main()