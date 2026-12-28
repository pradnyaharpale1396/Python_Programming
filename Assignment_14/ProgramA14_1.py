# Write a lambda function which accepts one number and return square of that number
# Function Name : Square
# Input : Integer
# Output : Integer
# Description : Write a lambda function which accepts one number and return square of that number

Square = lambda No : (No * No)

def main():
    Value = int(input("Enter the number : "))

    Ans = Square(Value)

    print("Square of number is : ", Ans)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_1.py
Enter the number : 4
Square of number is :  16

python ProgramA14_1.py
Enter the number : 6
Square of number is :  36

"""