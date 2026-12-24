# WAP which accepts one number and print cube of that number
# Function Name : Cube
# Input : 10
# Output : 100
# Description : Accept one number and print cube of that number.

def Cube(Value):
    Cube = 0
    Cube = (Value * Value * Value)
    return Cube

def main():
    No = int(input("Enter the number : "))
    Result = 0

    Result = Cube(No)

    print("Cube of entered number is : ", Result)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA9_4.py
Enter the number : 4
Cube of entered number is :  64

python ProgramA9_4.py
Enter the number : 8
Cube of entered number is :  512

"""
