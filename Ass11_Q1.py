#Wap which accepts one number and checks whether it is prime no or not
def ChkPrime(No):
    if No <= 1:
        print(No, "is not prime number")
        return

    count = 0
    for i in range(2, No):
        if No % i == 0:
            count = count + 1

    if count == 0:
        print(No, "is prime number")
    else:
        print(No, "is not prime number")


def main():
    No = int(input("Enter a number:"))
    ChkPrime(No)


if __name__ == "__main__":
    main()