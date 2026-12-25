# WAP which accepts one number and check whether it is prime or not
# Function Name : ChkPrime
# Input : 11
# Output : Prime Number
# Description : Accept one number and check whether it is prime or not

def ChkPrime(No):
    if(No <= 1):
        return False

    i = 2

    while(i < No):
        if((No % i) == 0):
            return False
        i = i + 1

    return True

def main():
    Value = int(input("Enter the number : "))

    Result = ChkPrime(Value)

    if(Result == True):
        print("Number is Prime")
    else:
        print("Number is not Prime")

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA11_1.py
Enter the number : 7
Number is Prime

python ProgramA11_1.py
Enter the number : 9
Number is not Prime

"""