#WAP which accepts Radius of circle and print area of circle
Pi = 3.14
def Area( r):
    Area = Pi *r*r
    print(Area ,"is area of Circle")
    

def main():
    r = float(input("Enter Radius:"))
    Area(  r)

if __name__ == "__main__":
 main()