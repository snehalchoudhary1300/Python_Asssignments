#WAP which accepts one no and prints all odd numbers till that number
def DisplayOdd(No):
    for i in range(1,No+1,2):
        print(i)

def main():
    No = int(input("Enter number:"))
    DisplayOdd(No)

if __name__ == "__main__":
    main()
