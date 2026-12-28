# Write a lambda function which accepts three numbers and returns largest number
# Function Name : LargestNumber
# Input : Integer, Integer, Integer
# Output : Integer
# Description : Write a lambda function which accepts two numbers and returns largest number

LargestNumber = lambda Value1, Value2, Value3 : Value1 if ((Value1 > Value2) and (Value1 > Value3)) else Value2 if ((Value2 > Value1) and (Value2 > Value3)) else Value3 if ((Value3 > Value1) and (Value3 > Value2)) else "Invalid number"

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter third number : "))

    Result = LargestNumber(No1, No2, No3)

    print("Largest Number is : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 


python ProgramA14_10.py
Enter first number : 10
Enter second number : 20
Enter third number : 30
Largest Number is :  30

python ProgramA14_10.py
Enter first number : 30
Enter second number : 80
Enter third number : 10
Largest Number is :  80

python ProgramA14_10.py
Enter first number : 230
Enter second number : 190
Enter third number : 120
Largest Number is :  230

python ProgramA14_10.py
Enter first number : 12
Enter second number : 12
Enter third number : 12
Largest Number is :  Invalid number

"""