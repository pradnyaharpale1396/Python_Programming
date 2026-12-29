# WAP which accepts number from user and print that number of "*" on screen
# Function Name : DisplayPattern()
# Input : Integer
# Output : *
# Description :  Program which accepts number from user and print that number of "*" on screen

def DisplayPattern(No):
    i = 1
    while(i <= No):
        print("*", end = "\t")
        i = i + 1

def main():
    Value = int(input("Enter the number : "))

    DisplayPattern(Value)  

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_8.py
Enter the number : 5
*       *       *       *       *

python ProgramA16_8.py
Enter the number : 8
*       *       *       *       *       *       *       *

"""