#Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
CheckLength = lambda Name: len(Name) > 5

def main():

    Data = []

    for i in range(5):
        Name = input("Enter string: ")
        Data.append(Name)

    print("Input Data:", Data)

    FData = list(filter(CheckLength, Data))

    print("Data after Filter:", FData)


if __name__ == "__main__":
    main()