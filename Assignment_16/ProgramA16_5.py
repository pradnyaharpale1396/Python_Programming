# WAP which display 10 to 1 on screen
# Function Name : ReverseDisplay()
# Input : Integer
# Output : Reverse order of integers
# Description :  Program which display 10 to 1 on screen

def ReverseDisplay(No):
    i = 1
    while(No >= i):
        print(No, end = "\t")
        No = No - 1

def main():
    Value = int(input("Enter the number : "))

    print("Reverse order is : ")

    ReverseDisplay(Value)    

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_5.py
Enter the number : 10
Reverse order is : 
10      9       8       7       6       5       4       3       2       1

python ProgramA16_5.py
Enter the number : 6
Reverse order is : 
6       5       4       3       2       1

"""