# WAP which accepts one number and print count of digits in that number
# Function Name : CountDigits
# Input : 7521
# Output : 4
# Description : Accept one number and print count of digits in that number

def CountDigits(No):
    Count = 0

    if(No == 0):
        return 1

    while(No != 0):
        Count = Count + 1
        No = int(No / 10)

    return Count

def main():
    Value = int(input("Enter the number : "))

    Result = CountDigits(Value)

    print("Count of digits are : ", Result)

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA11_2.py
Enter the number : 7541
Count of digits are :  4

python ProgramA11_2.py
Enter the number : 754
Count of digits are :  3

python ProgramA11_2.py
Enter the number : 75
Count of digits are :  2

"""