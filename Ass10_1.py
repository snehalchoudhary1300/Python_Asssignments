#Wap  which accepts 1 no and print multiplication table of that number
def Table(No):
    for i in range(1,11):
        print(No*i)

def main():
    No = int(input("Enter a number :"))
    Table(No)
if __name__ == "__main__":
    main()