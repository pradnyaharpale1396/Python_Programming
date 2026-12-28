# Write a lambda function which accepts one number and return cube of that number
# Function Name : Cube
# Input : Integer
# Output : Integer
# Description : Write a lambda function which accepts one number and return cube of that number

Cube = lambda No : (No ** 3)

def main():
    Value = int(input("Enter the number : "))

    Ans = Cube(Value)

    print("Cube of number is : ", Ans)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_2.py
Enter the number : 2
Cube of number is :  8

python ProgramA14_2.py
Enter the number : 8
Cube of number is :  512

"""