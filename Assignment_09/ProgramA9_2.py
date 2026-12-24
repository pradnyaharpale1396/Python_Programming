# WAP which contains one function named as ChkGreater() that accepts two numbers and prints the greater number
# Function Name : ChkGreater
# Input : 10 20
# Output : 20 is greater
# Description : Accept two numbers and print the greater number.

def ChkGreater(Value1, Value2):
    if(Value1 > Value2):
        print(Value1, "is greater")
    elif(Value2 > Value1):
        print(Value2, "is greater")
    else:
        print("Both numbers are equal")

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    ChkGreater(No1, No2)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA9_2.py
Enter first number : 10
Enter second number : 20
10 is greater

python ProgramA9_2.py
Enter first number : 45
Enter second number : 88
88 is greater

python ProgramA9_2.py
Enter first number : 44
Enter second number : 44
Both numbers are equal

python ProgramA9_2.py
Enter first number : -20
Enter second number : 10
10 is greater

"""
