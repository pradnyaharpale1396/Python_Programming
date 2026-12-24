# WAP which accepts one number and print factorial of that number
# Function Name : Factorial
# Input : 5
# Output : 120
# Description : Accept one number and print factorial of that number

def Factorial(No):
    i = 1
    Fact = 1
    while( i <= No):
        Fact = Fact * i
        i = i + 1
    return Fact

def main():
    Value = int(input("Enter the number : "))
    
    Result = Factorial(Value)

    print("Factorial of ", Value, "is : ", Result)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA10_3.py
Enter the number : 5
Factorial of  5 is :  120

python ProgramA10_3.py
Enter the number : 6
Factorial of  6 is :  720

python ProgramA10_3.py
Enter the number : 4
Factorial of  4 is :  24

"""