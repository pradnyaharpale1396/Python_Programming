# WAP which accepts one number and print all odd numbers till that number
# Function Name : AllOdd
# Input : 10
# Output : 3    5   7   9   
# Description : Accept one number and print all odd numbers till that number

def AllOdd(No):
    i = 1
    while ( i <= No):
        if(( i % 2) != 0) :
            print (i, end = "   ")
        i = i + 1

def main():
    Value = int(input("Enter the number : "))
    
    AllOdd(Value)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA10_5.py
Enter the number : 10
1   3   5   7   9  

python ProgramA10_5.py
Enter the number : 20
1   3   5   7   9   11   13   15   17   19  

"""