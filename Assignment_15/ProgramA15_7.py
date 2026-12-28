# Write a lambda function using filter() which accepts list of strings and return list of strings having length greater than 5
# Function Name : StringLen
# Input : list of Integer
# Output : String length greater than 5
# Description : Lambda function using filter() which accepts list of strings and return list of strings having length greater than 5

StringLen = lambda Value : len(Value) > 5

def main():
    Data = []
    Size = int(input("Enter the size of element in list: "))

    print("Enter the element in list : ")

    for i in range(Size):
        No = input()
        Data.append(No)

    print("Elements in list are : ", Data)

    FData = list(filter(StringLen, Data))

    print("String length greater than 5 is : ", FData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_7.py 
Enter the size of element in list: 4
Enter the element in list : 
New
LB
Python
class
Elements in list are :  ['New', 'LB', 'Python', 'class']
String length greater than 5 is :  ['Python']


"""