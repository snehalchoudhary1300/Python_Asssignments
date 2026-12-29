#Write a lambda function which accepts three numbers and returns the largest number.

Maximum = lambda A, B, C: A if A > B and A > C else (B if B > C else C)

def main():

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))
    C = int(input("Enter third number: "))

    Result = Maximum(A, B, C)

    print("Largest Number:", Result)


if __name__ == "__main__":
    main()