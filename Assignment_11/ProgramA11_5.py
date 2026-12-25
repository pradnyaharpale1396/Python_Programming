# WAP which accepts one number and check whether it is palindrome or not
# Function Name : CheckPalindrome
# Input : 121
# Output : Palindrome
# Description : Accept one number and check whether it is palindrome or not

def ChkPalindrome(No):
    Original = No
    Reverse = 0

    if(No < 0):
        return False

    while(No != 0):
        Digit = No % 10

        Reverse = (Reverse * 10) + Digit

        No = int(No / 10)

    if(Original == Reverse):
        return True
    else:
        return False

def main():
    Value = int(input("Enter number : "))

    Result = ChkPalindrome(Value)

    if(Result == True):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA11_5.py
Enter number : 121
Palindrome

python ProgramA11_5.py
Enter number : 131
Palindrome

python ProgramA11_5.py
Enter number : 123
Not Palindrome

python ProgramA11_5.py
Enter number : 223
Not Palindrome

"""