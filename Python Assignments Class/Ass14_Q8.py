#Write a lambda function which accepts two numbers and returns addition.Addition = lambda A, B: A + B

Addition = lambda A, B: A + B

def main():

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    Result = Addition(A, B)

    print("Addition:", Result)


if __name__ == "__main__":
    main()
