# WAP which accepts one number and print that many numbers starting from 1
# Function Name : Display
# Input : 5
# Output : 1    2   3   4   5
# Description : Accept one number and print that many numbers starting from 1

def Display(No):
    i = 1

    while(i <= No):
        print(i, end=" ")
        i = i + 1

def main():
    Value = int(input("Enter number : "))

    Display(Value)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA12_4.py
Enter number : 5
1 2 3 4 5 

python ProgramA12_4.py
Enter number : 8
1 2 3 4 5 6 7 8 


"""