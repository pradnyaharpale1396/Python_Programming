# WAP which accepts length and width of rectangle and print area
# Function Name : RectangleArea
# Input : 20.5, 30.5
# Output : 625.25
# Description : Accept ength and width of rectangle and print area

def RectangleArea(Length, Width):
    Area = Length * Width
    return Area

def main():
    Value1 = float(input("Enter length : "))
    Value2 = float(input("Enter width : "))

    Result = RectangleArea(Value1, Value2)

    print("Area of Rectangle :", Result)

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA13_1.py
Enter length : 20.5
Enter width : 30.5
Area of Rectangle : 625.25


"""