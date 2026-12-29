# WAP which accepts number from user and check whether that number is positive or negative or zero
# Function Name : ChkNum()
# Input : Integer
# Output : Integer is postive or negative or zero
# Description :  Program which accepts number from user and check whether that number is positive or negative or zero

def ChkNum(No):
    if( No > 0):
        print("Positive Number")
    elif (No < 0):
        print("Negative Number")
    else:
        print("Zero")

def main():
    Value = int(input("Enter the number : "))

    ChkNum(Value)    

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_6.py
Enter the number : 23
Positive Number

python ProgramA16_6.py
Enter the number : -15
Negative Number

python ProgramA16_6.py
Enter the number : 0
Zero

"""