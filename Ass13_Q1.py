#WAP which accepts length and widht of rectangle and prints area
def Area(l , b):
    Area = l*b
    print(Area ,"is area of rectangle")
    pass

def main():
    l = int(input("Enter length :"))
    b = int(input("Enter breadth :"))
    Area(l , b)

if __name__ == "__main__":
 main()