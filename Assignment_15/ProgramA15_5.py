# Write a lambda function using reduce() which accepts list of numbers and return maximum element
# Function Name : Maximmum
# Input : list of Integer
# Output : Max of integer from list
# Description : Lambda function using reduce() which accepts list of numbers and return maximum element

from functools import reduce

Maximmum = lambda Value1, Value2 : Value1 if (Value1 > Value2) else Value2

def main():
    Data = []
    Size = int(input("Enter the size of element in list: "))

    print("Enter the element in list : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Elements in list are : ", Data)

    RData = reduce(Maximmum, Data)

    print("Maxmimum number in the list is : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_5.py
 
Enter the size of element in list: 4
Enter the element in list : 
23
32
78 
56
Elements in list are :  [23, 32, 78, 56]
Maxmimum number in the list is :  78

python ProgramA15_5.py 
Enter the size of element in list: 3
Enter the element in list : 
129 
324 
458
Elements in list are :  [129, 324, 458]
Maxmimum number in the list is :  458


"""