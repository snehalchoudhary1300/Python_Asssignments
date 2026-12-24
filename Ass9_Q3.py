#Wap which accepts 1 no and prints square of that number
def Square(No):
    return No*No
   

def main():
    No = int(input("Enter a number: "))
    result = Square(No)
    print("Square of", No, "is", result)

if __name__ == "__main__":
    main()