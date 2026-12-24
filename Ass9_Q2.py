  #which contains one function ChkGreater() that accepts two no and prints the greater number
def ChkGreater(No1,No2):
    if No1 > No2:
        print("Greater number is :",No1)
    else:
        print("Greater number is :",No2)
    

def main():
    print("Enter two numbers:")
    No1 = int(input())
    No2 = int(input())

    ChkGreater(No1,No2)

if __name__ == "__main__":
    main()