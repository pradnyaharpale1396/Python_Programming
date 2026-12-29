# WAP which display first 10 even numbers on screen
# Function Name : DisplayEven()
# Input : Integer
# Output : First 10 even integers
# Description :  Program which display first 10 even numbers on screen

def DisplayEven(No):
    i = 1
    Count = 0
    while(Count < No):
        if((i % 2) == 0):
            print(i, end = "\t")
            Count = Count + 1
        i = i + 1

def main():
    Value = int(input("Enter the number : "))

    DisplayEven(Value)  

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_9.py
Enter the number : 10
2       4       6       8       10      12      14      16      18      20

python ProgramA16_9.py
Enter the number : 5
2       4       6       8       10

"""