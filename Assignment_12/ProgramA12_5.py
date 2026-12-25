# WAP which accepts one number and print that many numbers starting from 1
# Function Name : DisplayReverse
# Input : 5
# Output : 5   4   3   2   1
# Description : Accept one number and print that many numbers starting from 1

def DisplayReverse(No):
    i = No

    while(i >= 1):
        print(i, end=" ")
        i = i - 1

def main():
    Value = int(input("Enter number : "))

    DisplayReverse(Value)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA12_5.py
Enter number : 8
8 7 6 5 4 3 2 1 

python ProgramA12_5.py
Enter number : 4
4 3 2 1 


"""