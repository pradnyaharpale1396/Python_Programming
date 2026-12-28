# Write a lambda function which accepts two numbers and return maximum number
# Function Name : Maximmum
# Input : Integer
# Output : Integer
# Description : Write a lambda function which accepts two numbers and return maximum number

Maximmum = lambda Value1, Value2 : Value1 if (Value1 > Value2) else Value2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Max = Maximmum(No1, No2)

    print("Maximmum of two numbers is : ", Max)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_3.py
Enter first number : 20
Enter second number : 12
Maximmum of two numbers is :  20

python ProgramA14_3.py
Enter first number : 30
Enter second number : 60
Maximmum of two numbers is :  60

"""