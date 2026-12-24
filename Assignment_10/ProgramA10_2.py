# WAP which accepts one number and print sum of first N natural numbers
# Function Name : SumNatural
# Input : 5
# Output : 15
# Description : Accept one number and print sum of first N natural numbers

def SumNatural(No):
    i = 0
    Sum = 0
    while( i <= No):
        Sum = Sum + i
        i = i + 1
    return Sum

def main():
    Value = int(input("Enter the number : "))
    
    Result = SumNatural(Value)

    print("Sum of first", Value, "numbers is : ", Result)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA10_2.py
Enter the number : 3
Sum of first 3 numbers is :  6

python ProgramA10_2.py
Enter the number : 5
Sum of first 5 numbers is :  15

python ProgramA10_2.py
Enter the number : 10
Sum of first 10 numbers is :  55

"""