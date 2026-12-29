# Create a module named as Arithmetic which contains 4 function as Add, Sub(), Mult() and Div(). All functions accepts two parameters as numbers and perform  operation
# Write a python program which call all the functions from arthimetic module by accepting the parameter from user.
# Function Name : Arithemetic()
# Input : Integer
# Output : Add, Sub, Mult & Div of Integer
# Description :  Program which call all the functions from arthimetic module by accepting the parameter from user.

from Arithmetic import *

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Addition = Add(No1, No2)
    print("Addition of two numbers is : ", Addition)

    Substraction = Sub(No1, No2)
    print("Substraction of two numbers is : ", Substraction)

    Multiplication = Mult(No1, No2)
    print("Multiplication of two numbers is : ", Multiplication)

    Division = Div(No1, No2)
    print("Division of two numbers is : ", Division)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_1.py

Enter first number : 20
Enter second number : 40

Addition of two numbers is :  60
Substraction of two numbers is :  -20
Multiplication of two numbers is :  800
Division of two numbers is :  0.5


"""