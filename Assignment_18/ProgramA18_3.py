# Write a python program which accepts N numbers from user and store it into list.Return minimum number from that list.
# Function Name : ListMinimum()
# Input : 13   5   45  7   4   56   34
# Output : 56
# Description :  Program which accepts N numbers from user and store it into list.Return minimum number from that list.

from functools import reduce

def ListMinimum(No1, No2):
    if(No1 < No2):
        return No1
    elif(No2 < No1):
        return No2
    else:
        print("Both are same")

def main():
    Data = []
    Size = int(input("Enter the size of elements in list: "))

    print("Enter the elements : ")

    for i in range(Size):
       No = int(input())
       Data.append(No)
    
    print("Elements in list are : ", Data)

    RData = reduce(ListMinimum, Data)

    print("Minimum number from list of elements is : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA18_3.py
Enter the size of elements in list: 6
Enter the elements : 
54
24
42 
12 
43
11
Elements in list are :  [54, 24, 42, 12, 43, 11]
Minimum number from list of elements is :  11

python ProgramA18_3.py
Enter the size of elements in list: 6
Enter the elements : 
13
5
45
7
4
56
Elements in list are :  [13, 5, 45, 7, 4, 56]
Minimum number from list of elements is :  4

"""