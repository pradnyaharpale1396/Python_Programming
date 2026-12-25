# WAP which accepts one number and check whether it is perfect number or not
# Function Name : ChkPerfect
# Input : 6
# Output : Perfect Number
# Description : Accept one number and check whether it is perfect number or not

def ChkPerfect(No):
    if(No <= 1):
        return False

    i = 1
    Sum = 0

    while(i < No):
        if((No % i) == 0):
            Sum = Sum + i

        i = i + 1

    if(Sum == No):
        return True
    else:
        return False

def main():
    Value = int(input("Enter number : "))

    Result = ChkPerfect(Value)

    if(Result == True):
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA13_3.py
Enter number : 6
Perfect Number

python ProgramA13_3.py
Enter number : 5
Not Perfect Number

"""