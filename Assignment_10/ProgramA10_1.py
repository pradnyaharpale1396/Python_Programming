# WAP which accepts one number and print multiplication table of that number
# Function Name : MultiplicationTable
# Input : 2
# Output : 2   4   6   8   10  12  14  16  18  20
# Description : Accept one number and print multiplication table of that number

def MultiplicationTable(No):
    for i in range(1, 11):
        print(No * i, end = "     ")

def main():
    Value = int(input("Enter the number : "))
    print("Multiplication of table ", Value, "is : ")

    MultiplicationTable(Value)

if __name__ == "__main__" :
    main()

"""
Output :

python ProgramA10_1.py
Enter the number : 2
Multiplication of table  2 is : 
2     4     6     8     10     12     14     16     18     20  

python ProgramA10_1.py
Enter the number : 8
Multiplication of table  8 is : 
8     16     24     32     40     48     56     64     72     80 

"""