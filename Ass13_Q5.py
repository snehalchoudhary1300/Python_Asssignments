#WAP which accepts marks and displays grade condition >= 75 --> distinction ,>= 60 --> first class,
def Display_Grade(marks):
    if marks < 0 or marks > 100:
        print("Invalid marks. Enter a value between 0 and 100.")
    elif marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    marks = float(input("Enter marks: "))
    Display_Grade(marks)

if __name__ == "__main__":
    main()