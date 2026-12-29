# WAP which contains one function named as ChkNum() which accepts one parameter as number. IF number is even then it should display "Even number" otherwise display "Odd number" on console
# Function Name : ChkNum()
# Input : Integer
# Output : Display integer is even or odd
# Description :  Program which contains one function named as ChkNum() which accepts one parameter as number. IF number is even then it should display "Even number" otherwise display "Odd number" on console

def  ChkNum(No):
    if((No % 2) == 0):
        print("Even number")
    else:
        print("Odd number")
    

def main():
    Value = int(input("Enter the number: "))

    ChkNum(Value)

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_2.py
Enter the number: 11
Odd number

python ProgramA16_2.py
Enter the number: 8
Even number

python ProgramA16_2.py 
Enter the number: 0
Even number

"""