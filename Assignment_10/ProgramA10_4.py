# WAP which accepts one number and print all even numbers till that number
# Function Name : AllEven
# Input : 10
# Output : 2    4   6   8   10
# Description : Accept one number and print all even numbers till that number

def AllEven(No):
    i = 1
    while ( i <= No):
        if(( i % 2) == 0) :
            print (i, end = "   ")
        i = i + 1

def main():
    Value = int(input("Enter the number : "))
    
    AllEven(Value)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA10_4.py
Enter the number : 10
2   4   6   8   10   

python ProgramA10_4.py
Enter the number : 15
2   4   6   8   10   12   14 

"""