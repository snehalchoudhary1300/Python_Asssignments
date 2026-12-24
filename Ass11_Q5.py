#WAP which accepts one number and check whether it is palindrome or not
def Palindrome(No):
    temp = No
    rev = 0
    while No != 0:
        digit = No % 10
        rev = rev * 10 + digit
        No = No // 10

    if temp == rev:
        print(temp, "is a palindrome")
    else:
        print(temp, "is not a palindrome")

def main():
    No = int(input("Enter a number:"))
    Palindrome(No)
    

if __name__ == "__main__":
    main()