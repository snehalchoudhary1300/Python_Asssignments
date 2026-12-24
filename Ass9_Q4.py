#Wap which accept 1 number and prints cube of that no
def Cube(No):
    return  No*No*No

def main():
    No = int(input("Enter no:"))
    result = Cube(No)
    print("Cube of",No,"is", result)

if __name__ == "__main__":
    main()
