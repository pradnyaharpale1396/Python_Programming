# Write program which accept one number from user and return addition of its factors
# Function Name : DisplayFactors()
# Input : 12
# Output : 28(1+2+3+4+6+12)      
# Description :  Program which accept one number from user and return addition of its factors

def DisplayFactors(No):
    i = 1
    Sum = 0
    while(i <= No):
        if( (No % i) == 0):
            Sum = Sum + i
        i  = i + 1
    return Sum

def main():
    Value = int(input("Enter the number : "))

    Result = DisplayFactors(Value)

    print("Sum of factors of" ,Value, "is : ", Result)
    

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_4.py
Enter the number : 6
Factors of number 6 is :  12

python ProgramA17_4.py
Enter the number : 12
Sum of factors of 12 is :  28

"""