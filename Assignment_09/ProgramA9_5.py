# WAP accepts one number and check whether it is divisble by 3
# Function Name : ChkDivisibility
# Input : 15
# Output : Divisble by 3 and 5
# Description : Accept one number and check whether it is divisble by 3.

def ChkDivisibility(No):
    if(((No % 3) == 0) and ((No % 5) == 0)):
        print("Divisible by 3 and 5")
    elif((No % 3) == 0):
        print("Number is divisible by 3")
    elif((No % 5) == 0):
        print("Number is divisible by 5")
    else:
        print("Not Divisible by 3 and 5")

def main():
    Value = int(input("Enter the number : "))

    ChkDivisibility(Value)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA9_5.py
Enter the number : 15
Divisible by 3 and 5

python ProgramA9_5.py
Enter the number : 17
Not Divisible by 3 and 5

python ProgramA9_5.py
Enter the number : 42
Number is divisible by 3

python ProgramA9_5.py
Enter the number : 55
Number is divisible by 5

"""
