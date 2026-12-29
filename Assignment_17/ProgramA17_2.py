# Write program which accept one number and display the below pattern
# Function Name : DisplayPattern()
# Input : 5
# Output : 
# *     *       *       *       *       
# *     *       *       *       *       
# *     *       *       *       *       
# *     *       *       *       *       
# *     *       *       *       *       
# Description :  Program which accept one number and display the below pattern

def DisplayPattern(No):
    for i in range(No):
        for j in range (No):
            print("*", end = "\t")
            j = j + 1
        i = i + 1
        print()

def main():
    Value = int(input("Enter the number : "))

    DisplayPattern(Value)
    

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA17_2.py
Enter the number : 5
*       *       *       *       *
*       *       *       *       *
*       *       *       *       *
*       *       *       *       *
*       *       *       *       *

python ProgramA17_2.py
Enter the number : 3
*       *       *
*       *       *
*       *       *

"""