# Write program which accept one number and display below pattern
# Function Name : DisplayPattern()
# Input : 5
# Output :
#   1       2       3       4       5  
#   1       2       3       4       5  
#   1       2       3       4       5  
#   1       2       3       4       5  
#   1       2       3       4       5  
# Description :  Program which accept one number and display below pattern

def DisplayPattern(No):
    for i in range(1,No+1):
        for j in range(1,No+1):
            print(j, end = "\t")
        print()

def main():
    Value = int(input("Enter the number : "))

    DisplayPattern(Value) 

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_7.py
Enter the number : 4
1       2       3       4
1       2       3       4
1       2       3       4
1       2       3       4

python ProgramA17_7.py
Enter the number : 5
1       2       3       4       5
1       2       3       4       5
1       2       3       4       5
1       2       3       4       5
1       2       3       4       5

python ProgramA17_7.py
Enter the number : 2
1       2
1       2

"""