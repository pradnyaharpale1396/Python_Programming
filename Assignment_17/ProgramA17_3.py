# Write program which accept one number from user and return its factorial
# Function Name : DisplayFactorial()
# Input : 5
# Output : 120      
# Description :  Program which accept one number from user and return its factorial

def DisplayFactorial(No):
    i = 1
    Fact = 1
    while(i <= No):
        Fact = Fact * i
        i  = i + 1
    return Fact

def main():
    Value = int(input("Enter the number : "))

    Result = DisplayFactorial(Value)

    print("Factorial of number is : ", Result)
    

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_3.py
Enter the number : 5
Factorial of number is :  120

python ProgramA17_3.py
Enter the number : 4
Factorial of number is :  24

"""