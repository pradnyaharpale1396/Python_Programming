# Write a lambda function which accepts two numbers and returns multiplication
# Function Name : Multiplication
# Input : Integer, Integer
# Output : Integer
# Description : Write a lambda function which accepts two numbers and returns multiplication

Multiplication = lambda Value1, Value2 : (Value1 * Value2)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Product = Multiplication(No1, No2)

    print("Multiplication of two numbers is : ", Product)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_9.py
Enter first number : 6
Enter second number : 6
Multiplication of two numbers is :  36

python ProgramA14_9.py
Enter first number : 9
Enter second number : 8
Multiplication of two numbers is :  72

python ProgramA14_9.py
Enter first number : 13
Enter second number : 5
Multiplication of two numbers is :  65

"""