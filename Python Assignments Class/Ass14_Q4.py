#Write a lambda function which accepts two  number and returns minimum number.

MinNum = lambda No1, No2: No1 if No1 < No2 else No2

Value1 = int(input("Enter first number: "))
Value2 = int(input("Enter second number: "))

Result = MinNum(Value1, Value2)
print("Minimum number is:", Result)