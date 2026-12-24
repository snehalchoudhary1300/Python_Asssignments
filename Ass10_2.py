#WAp which accepts 1 no and prints sum of first N natural numbers
def Sum(No):
    total =  0
    for i in range(1,No+1):
        total = total + i
    return total

def main():
    No = int(input("Enter a number :"))
    result = Sum(No)
    print("Sum of First", No,"Natural number is ",result)

    

if __name__ == "__main__":
    main()