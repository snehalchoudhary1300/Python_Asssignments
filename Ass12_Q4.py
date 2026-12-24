#WAP which accepts one number and prints that  many numbers starting from 1
def Print_Number(No):
    for i in range(1, No + 1):
        print(i)


def main():
    No = int(input("Enter number:"))
    Print_Number(No)

if __name__ == "__main__":
    main()
