# WAP which contains one function that accept one number from user and return true if number is divisible by 5 otherwise return false
# Function Name : DivisibilityByFive()
# Input : Integer
# Output : Boolean
# Description :  Program which contains one function that accept one number from user and return true if number is divisible by 5 otherwise return false

def DivisibilityByFive(No):
    if( (No % 5) == 0):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    BRet = DivisibilityByFive(Value)  

    print("Number is divisible by 5 : ", BRet)  

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_7.py
Enter the number : 8
Number is divisible by 5 :  False

python ProgramA16_7.py
Enter the number : 45
Number is divisible by 5 :  True


"""