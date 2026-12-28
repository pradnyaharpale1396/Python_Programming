# Write a lambda function using reduce() which accepts list of numbers and return minimum element
# Function Name : Minimum
# Input : list of Integer
# Output : Min of integer from list
# Description : Lambda function using reduce() which accepts list of numbers and return minimum element

from functools import reduce

Minimum = lambda Value1, Value2 : Value1 if (Value1 < Value2) else Value2

def main():
    Data = []
    Size = int(input("Enter the size of element in list: "))

    print("Enter the element in list : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Elements in list are : ", Data)

    RData = reduce(Minimum, Data)

    print("Minimum number in the list is : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_6.py
 
Enter the size of element in list: 4
Enter the element in list : 
12
23
45
56
Elements in list are :  [12, 23, 45, 56]
Minimum number in the list is :  12

python ProgramA15_6.py 
Enter the size of element in list: 6
Enter the element in list : 
83
23
67
22 
67  
56
Elements in list are :  [83, 23, 67, 22, 67, 56]
Minimum number in the list is :  22

"""