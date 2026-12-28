# Write a lambda function which accepts one numbers and return true if number is divisible by 5
# Function Name : CheckDivisibility
# Input : Integer
# Output : Boolean
# Description : Write a lambda function which accepts one numbers and return true if number is divisible by 5

CheckDivisibility = lambda Value : True if ((Value % 5) == 0) else False

def main():
    No = int(input("Enter first number : "))

    Result = CheckDivisibility(No)

    print(No, "is divisible by 5 which is : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 


cubepython ProgramA14_7.py
Enter first number : 25
25 is divisible by 5 which is :  True

cubepython ProgramA14_7.py
Enter first number : 28
28 is divisible by 5 which is :  False

cubepython ProgramA14_7.py
Enter first number : 55
55 is divisible by 5 which is :  True

cubepython ProgramA14_7.py
Enter first number : 74
74 is divisible by 5 which is :  False

"""