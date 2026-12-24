#wap which accepts one no and checks  whether it is divisible by 3 and 5

def ChkDivisible(No):
    if No % 3 == 0 and  No % 5 == 0:
        return True
    else:
        return False

def main():
    No = int(input("Enter a number:"))
    result = ChkDivisible(No)
    if result == True:
        print(No, "is Divisible by 3 and 5")
        
    else:
        print(No, "is not Divisible by 3 and 5")




if __name__ == "__main__":
    main()