# WAP which accepts one number and print binary equivalent
# Function Name : DisplayBinary
# Input : 10
# Output : 1010
# Description : Accept one number and print binary equivalent

def DisplayBinary(No):
    if(No == 0):
        return "0"

    Binary = ""

    while(No > 0):
        Digit = No % 2

        Binary = str(Digit) + Binary

        No = int(No /2)

    return Binary

def main():
    Value = int(input("Enter number : "))

    Result = DisplayBinary(Value)

    print("Binary Equivalent :", Result)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA13_4.py
Enter number : 10
Binary Equivalent : 1010

python ProgramA13_4.py
Enter number : 8
Binary Equivalent : 1000

"""