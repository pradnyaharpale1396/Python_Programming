# WAP which accepts accepts marks and display grades
# Function Name : DisplayGrade
# Input : 
# 75 to 100: Distinction
# 60 to below 75: First Class
# 50 to below 60: Second Class
# Below 50: Fail

# Output : 1010
# Description : Accept accepts marks and display grades

def DisplayGrade(Marks):
    if(Marks >= 75):
        return "Distinction"

    elif(Marks >= 60):
        return "First Class"

    elif(Marks >= 50):
        return "Second Class"

    else:
        return "Fail"

def main():
    Value = float(input("Enter marks : "))

    if(Value < 0 or Value > 100):
        print("Invalid marks")
        return

    Result = DisplayGrade(Value)

    print("Grade :", Result)

if __name__ == "__main__":
    main()


"""
Output :

python ProgramA13_5.py
Enter marks : 85
Grade : Distinction

python ProgramA13_5.py
Enter marks : 50
Grade : Second Class

python ProgramA13_5.py
Enter marks : 33
Grade : Fail

python ProgramA13_5.py
Enter marks : 71
Grade : First Class

"""