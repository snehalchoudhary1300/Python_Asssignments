#WAp which accepts 1 no and prints factorial of that number
def Factorial(No):
    fact = 1
    for i in range(1,No + 1):
        fact = fact*i
    return fact
def main():
    No = int(input("enter a number:"))
    result = Factorial(No)
    print("Factorail of ",No ,"is",result)
if __name__ == "__main__":
    main()