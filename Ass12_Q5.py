#WAP which accepts one number and prints that  many numbers in reverse
def Print_Number(No):
    for i in range(No , 0 ,-1):
        print(i)


def main():
    No = int(input("Enter number:"))
    Print_Number(No)

if __name__ == "__main__":
    main()
