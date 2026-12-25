# WAP which accepts radius of circle and print area
# Function Name : CircleArea
# Input : 7.5
# Output : 176.625
# Description : Accept radius of circle and print area

def CircleArea(Radius):
    PI = 3.14
    Area = PI * Radius * Radius
    return Area

def main():
    Value = float(input("Enter radius : "))

    Result = CircleArea(Value)

    print("Area of Circle :", Result)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA13_2.py
Enter radius : 7.5
Area of Circle : 176.625

"""