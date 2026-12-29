# WAP which contains one function named as Add() which accepts two numbers from user and return addiiton of that two numbers. 
# Function Name : Add()
# Input : Integer, Integer
# Output : Addition of two number/integers
# Description :  Program which contains one function named as Add() which accepts two numbers from user and return addiiton of that two numbers. 

def  Add(No1, No2):
    Ans = 0
    Ans = (No1 + No2)
    return Ans    

def main():
    Value1 = int(input("Enter first number: "))
    Value2 = int(input("Enter second number: "))

    Result = Add(Value1, Value2)

    print("Addition of two numbers is : ",Result)

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_3.py
Enter first number: 11
Enter second number: 5
Addition of two numbers is :  16

python ProgramA16_3.py
Enter first number: 25
Enter second number: 40
Addition of two numbers is :  65

"""