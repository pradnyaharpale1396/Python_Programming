# Write a lambda function which accepts one numbers and return true if number is odd otherwise false
# Function Name : CheckOdd
# Input : Integer
# Output : Boolean
# Description : Write a lambda function which accepts one numbers and return true if number is odd otherwise false

CheckOdd = lambda Value : True if ((Value % 2) != 0) else False

def main():
    No = int(input("Enter first number : "))

    Result = CheckOdd(No)

    print(No, "is odd which is : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA14_6.py
Enter first number : 5
5 is odd which is :  True

cubepython ProgramA14_6.py
Enter first number : 6
6 is odd which is :  False

cubepython ProgramA14_6.py
Enter first number : 0
0 is odd which is :  False

cubepython ProgramA14_6.py  
Enter first number : -2
-2 is odd which is :  False

"""