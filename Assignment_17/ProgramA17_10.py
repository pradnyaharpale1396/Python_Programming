# Write program which accept one number and return addition of digits in that number
# Function Name : SumDigits()
# Input : 5187934
# Output : 37 
# Description :  Program which accept one number and return addition of digits in that number

def SumDigits(No):
    Sum = 0
    while(No != 0):
        iDigit = No % 10                             # Separate the last digit
        Sum = Sum + iDigit
        No = (No // 10)

    return Sum

def main():
    Value = int(input("Enter the number : "))

    Result = SumDigits(Value) 

    print("Sum of digits are : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_10.py
Enter the number : 1234
Sum of digits are :  10

python ProgramA17_10.py
Enter the number : 6464
Sum of digits are :  20

python ProgramA17_10.py
Enter the number : 52412
Sum of digits are :  14

"""