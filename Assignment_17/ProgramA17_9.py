# Write program which accept one number and return number of digits in that number
# Function Name : CountDigits()
# Input : 5187934
# Output : 7 
# Description :  Program which accept one number and return number of digits in that number

def CountDigits(No):
    Count = 0
    while(No != 0):
        iDigit = No % 10                             # Separate the last digit
        Count = Count + 1
        No = (No // 10)

    return Count

def main():
    Value = int(input("Enter the number : "))

    Result = CountDigits(Value) 

    print("Count of digits are : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_9.py
Enter the number : 3245355  
Count of digits are :  7

python ProgramA17_9.py
Enter the number : 325
Count of digits are :  3

"""