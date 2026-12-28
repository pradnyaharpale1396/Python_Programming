# Write a lambda function using reduce() which accepts list of numbers and return the product of all elements
# Function Name : Product
# Input : List of Integer
# Output : Product of List of integer
# Description : Lambda function using reduce() which accepts list of numbers and return the product of all elements

from functools import reduce

Product = lambda Value1, Value2 : (Value1 * Value2)

def main():
    Data = []
    Size = int(input("Enter the size of element in list: "))

    print("Enter the element in list : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Elements in list are : ", Data)

    RData = reduce(Product, Data)

    print("Product of all elements are : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_9.py
Enter the size of element in list: 4
Enter the element in list : 
2
3
4
5
Elements in list are :  [2, 3, 4, 5]
Product of all elements are :  120

"""