# Write a lambda function which accepts two numbers and returns addition
# Function Name : Addition
# Input : Integer, Integer
# Output : Integer
# Description : Write a lambda function which accepts two numbers and returns addition

Addition = lambda Value1, Value2 : (Value1 + Value2)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Sum = Addition(No1, No2)

    print("Addition of two numbers is : ", Sum)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_8.py
Enter first number : 40
Enter second number : 60
Addition of two numbers is :  100

python ProgramA14_8.py
Enter first number : 30
Enter second number : 50
Addition of two numbers is :  80

python ProgramA14_8.py
Enter first number : -40
Enter second number : -10
Addition of two numbers is :  -50

python ProgramA14_8.py
Enter first number : -40
Enter second number : 20
Addition of two numbers is :  -20

"""