#write a lambda function using reuce() which accepts a list of numbers and returns  th addition of  all the elements
from functools import reduce

def Addition(A, B):
    return A + B

def main():

    Data = []

    N = int(input("How many numbers? "))

    for i in range(N):
        No = int(input("Enter number: "))
        Data.append(No)

    print("Input Data:", Data)

    RData = reduce(Addition, Data)

    print("Data after Reduce:", RData)


if __name__ == "__main__":
    main()