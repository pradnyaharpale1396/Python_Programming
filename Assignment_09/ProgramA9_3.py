# WAP which accepts one number and print square of that number
# Function Name : Square
# Input : 10
# Output : 100
# Description : Accept one number and print square of that number.

def Square(Value):
    Sqr = 0
    Sqr = (Value * Value)
    return Sqr

def main():
    No = int(input("Enter the number : "))
    Result = 0

    Result = Square(No)

    print("Square of entered number is : ", Result)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA9_3.py
Enter the number : 5
Square of entered number is :  25

python ProgramA9_3.py
Enter the number : 6
Square of entered number is :  36

python ProgramA9_3.py 
Enter the number : 12
Square of entered number is :  144

"""
