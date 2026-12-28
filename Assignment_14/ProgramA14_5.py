# Write a lambda function which accepts one numbers and return true if number is even otherwise false
# Function Name : CheckEven
# Input : Integer
# Output : Boolean
# Description : Write a lambda function which accepts one numbers and return true if number is even otherwise false

CheckEven = lambda Value : True if ((Value % 2) == 0) else False

def main():
    No = int(input("Enter first number : "))

    Result = CheckEven(No)

    print(No, "is Even which is : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_5.py
Enter first number : 16
16 is Even which is :  True

python ProgramA14_5.py
Enter first number : 23
23 is Even which is :  False

python ProgramA14_5.py
Enter first number : 0
0 is Even which is :  True

python ProgramA14_5.py
Enter first number : -1
-1 is Even which is :  False

"""