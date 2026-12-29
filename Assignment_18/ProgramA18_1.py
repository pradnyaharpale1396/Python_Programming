# Write a python program which accepts N numbers from user and store it into list.Return addition of all the elements from that list
# Function Name : ListAddition()
# Input : 13   5   45  7   4   56
# Output : 130
# Description :  Program which accepts N numbers from user and store it into list.Return addition of all the elements from that list

from functools import reduce

def ListAddition(No1, No2):
    Ans = 0
    Ans = No1 + No2
    return Ans

def main():
    Data = []
    Size = int(input("Enter the size of elements in list: "))

    print("Enter the elements : ")

    for i in range(Size):
       No = int(input())
       Data.append(No)
    
    print("Elements in list are : ", Data)

    RData = reduce(ListAddition, Data)

    print("Addition of list of elements is : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA18_1.py
Enter the size of elements in list: 6
Enter the elements : 
1
2
3
4
5
6
Elements in list are :  [1, 2, 3, 4, 5, 6]
Addition of list of elements is :  21

python ProgramA18_1.py
Enter the size of elements in list: 6
Enter the elements : 
13
5
45
7
4
56
Elements in list are :  [13, 5, 45, 7, 4, 56]
Addition of list of elements is :  130


"""