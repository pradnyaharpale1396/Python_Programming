# WAP which accepts name from user and display the length of its name
# Function Name : DisplayLength()
# Input : String
# Output : Length of string
# Description :  Program which accepts name from user and display the length of its name

def DisplayLength(Str):
    StrValue = Str
    print("Length of name is : ", len(StrValue))

def main():
    Value = input("Enter the name : ")

    DisplayLength(Value)  

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA16_10.py
Enter the name : Marvellous
Length of name is :  10

python ProgramA16_10.py
Enter the name : Infosystems
Length of name is :  11

python ProgramA16_10.py
Enter the name : JayGanesh
Length of name is :  9

"""