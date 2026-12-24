def To_Binary(No):
    if No == 0:
        print("Binary is: 0")
        return

    binary = ""
    while No > 0:
        rem = No % 2
        binary = str(rem) + binary   # puts each new digit at the front
        No = No // 2

    print("Binary is:", binary)

def main():
    No = int(input("Enter a number: "))
    To_Binary(No)

if __name__ == "__main__":
    main()