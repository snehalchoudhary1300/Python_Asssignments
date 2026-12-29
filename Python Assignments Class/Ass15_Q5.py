# Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
from functools import reduce

Maximum = lambda A, B: A if A > B else B

def main():

    Data = []

    for i in range(5):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    RData = reduce(Maximum, Data)

    print("Maximum Number:", RData)


if __name__ == "__main__":
    main()