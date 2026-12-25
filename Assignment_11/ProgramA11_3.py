# WAP which accepts one number and print sum of digits in that number
# Function Name : SumDigits
# Input : 123
# Output : 6
# Description : Accept one number and print sum of digits in that number

def SumDigits(No):
    Sum = 0

    while(No != 0):
        Digit = No % 10

        Sum = Sum + Digit

        No = int(No / 10)

    return Sum

def main():
    Value = int(input("Enter number : "))

    Result = SumDigits(Value)

    print("Sum of digits :", Result)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA11_3.py
Enter number : 123
Sum of digits : 6

python ProgramA11_3.py
Enter number : 192
Sum of digits : 12

"""