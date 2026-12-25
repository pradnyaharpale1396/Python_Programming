# WAP which accept two number and prints addition, substraction, multiplication and division
# Function Name : Arithmetic
# Input : 10, 5
# Output : Number
# Description : Accept two number and prints addition, substraction, multiplication and division

def Arithmetic(No1, No2):
    print("Addition :", No1 + No2)
    print("Subtraction :", No1 - No2)
    print("Multiplication :", No1 * No2)
    print("Division :", No1 / No2)

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Arithmetic(Value1, Value2)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA12_3.py
Enter first number : 10
Enter second number : 5
Addition : 15
Subtraction : 5
Multiplication : 50
Division : 2.0

"""