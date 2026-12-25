# WAP which accepts one number and print reverse of that number
# Function Name : ReverseDigits
# Input : 123
# Output : 321
# Description : Accept one number and print reverse of that number

def ReverseDigits(No):
    Reverse = 0

    while(No != 0):
        Digit = No % 10

        Reverse = (Reverse * 10) + Digit

        No = int(No / 10)

    return Reverse

def main():
    Value = int(input("Enter number : "))

    Result = ReverseDigits(Value)

    print("Reverse of digits :", Result)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA11_4.py
Enter number : 455
Reverse of digits : 554

python ProgramA11_4.py
Enter number : 876
Reverse of digits : 678


"""