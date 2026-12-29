# Write program which accept one number from user and check whether number is prime or not.
# Function Name : ChkPrime()
# Input : 5
# Output : It is a prime number      
# Description :  Program which accept one number from user and check whether number is prime or not.

def ChkPrime(No):
    i = 1
    Count = 0
    while(i <= No):
        if( (No % i) == 0):
            Count = Count + 1
        i  = i + 1

    if(Count == 2):
        return True
    else:          
        return False

def main():
    Value = int(input("Enter the number : "))

    Result = ChkPrime(Value)

    if(Result == True):
        print("It is Prime Number")
    else:
        print("It is not Prime Number")
    

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_5.py
Enter the number : 2
It is Prime Number

python ProgramA17_5.py
Enter the number : 4
It is not Prime Number

python ProgramA17_5.py
Enter the number : 5
It is Prime Number

python ProgramA17_5.py
Enter the number : 7
It is Prime Number

python ProgramA17_5.py  
Enter the number : 12
It is not Prime Number

"""