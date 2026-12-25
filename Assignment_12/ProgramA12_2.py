# WAP which accept one number and print its factor
# Function Name : DisplayFactors
# Input : 12
# Output : 1    2   3   4   6   12
# Description : Accept one number and print its factor

def DisplayFactors(No):
    i = 1

    while(i <= No):
        if((No % i) == 0):
            print(i, end=" ")

        i = i + 1

def main():
    Value = int(input("Enter number : "))

    DisplayFactors(Value)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA12_2.py
Enter number : 12
1 2 3 4 6 12 

python ProgramA12_2.py
Enter number : 14
1 2 7 14 

"""