# Write a lambda function using reduce() which accepts list of numbers and return the addition of all elements
# Function Name : ListAddition
# Input : List of integers
# Output : Addition of list of integers
# Description : Lambda function using reduce() which accepts list of numbers and return the addition of all elements

from functools import reduce

ListAddition = lambda Value1, Value2 : Value1 + Value2

def main():
    Data = []
    Size = int(input("Enter the size of elements in list : "))

    print("Enter the elements of list : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("List of elements are : ",Data)

    RData = reduce(ListAddition, Data)

    print("Addition of list of elements after reduce() are : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_4.py 
Enter the size of elements in list : 4
Enter the elements of list : 
2
4
7
1
List of elements are :  [2, 4, 7, 1]
Addition of list of elements after reduce() are :  14

python ProgramA15_4.py 
Enter the size of elements in list : 3
Enter the elements of list : 
90
30
40
List of elements are :  [90, 30, 40]
Addition of list of elements after reduce() are :  160

"""