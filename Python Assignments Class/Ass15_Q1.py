#wap lambda function using map() which accepts a list of number and returns list of square of each no 
Square =  lambda No: No* No

def main():

    print("Enter numbers:")
    Data = list(map(int,input().split())) 

    print("Input data:",Data)

    MData = list(map(Square,Data))

    print("Data after map:",MData)

if __name__ =="__main__":
 main()