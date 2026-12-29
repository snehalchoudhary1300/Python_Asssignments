#Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.
from functools import reduce

Multiplication = lambda A, B: A * B

def main():

    Data = []

    for i in range(5):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    RData = reduce(Multiplication, Data)

    print("Product of all elements:", RData)


if __name__ == "__main__":
    main()