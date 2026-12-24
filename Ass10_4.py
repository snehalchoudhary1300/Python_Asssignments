#wap which accepts one no and prints all even numbers till that number
def DisplayEven(No):
    for i in range(2,No+1,2):
        print(i)

def main():
    No= int(input("Enter number:"))
    DisplayEven(No)
  
if __name__ == "__main__":
    main()