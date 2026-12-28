# Write a lambda function which accepts two numbers and return minimum number
# Function Name : Minimum
# Input : Integer
# Output : Integer
# Description : Write a lambda function which accepts two numbers and return minimum number

Minimum = lambda Value1, Value2 : Value1 if (Value1 < Value2) else Value2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Min = Minimum(No1, No2)

    print("Minimum of two numbers is : ", Min)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_4.py
Enter first number : 14
Enter second number : 24
Minimum of two numbers is :  14

python ProgramA14_4.py
Enter first number : 45
Enter second number : 33
Minimum of two numbers is :  33

"""