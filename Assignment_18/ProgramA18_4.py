# Write a python program which accepts N numbers from user and store it into list. Accept one another number from user and return frequency of that number from list
# Function Name : Search()
# # Input : 13   5   45  7   4   56   5   34  2   5   65
# Element to search : 5
# Output : 3
# Description :  Program which accepts N numbers from user and store it into list. Accept one another number from user and return frequency of that number from list

from functools import reduce

def Search(No, Num):
    Count = 0
    for i in range(len(No)):
        if(No[i] == Num):
            Count = Count + 1
    return Count


def main():
    Data = []
    Size = int(input("Enter the size of elements in list: "))

    print("Enter the elements : ")

    for i in range(Size):
       No = int(input())
       Data.append(No)
    
    print("Elements in list are : ", Data)

    Num = int(input("Enter the element to search : "))

    Result = Search(Data, Num)

    print("Count of",Num,"in list is : ", Result)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA18_4.py

Enter the size of elements in list: 5
Enter the elements : 
10
20
10
30
10
Elements in list are :  [10, 20, 10, 30, 10]
Enter the element to search : 10
Count of 10 in list is :  3

python ProgramA18_4.py

Enter the size of elements in list: 11
Enter the elements : 
13
5
45
7
4
56
5
34
2
5
65
Elements in list are :  [13, 5, 45, 7, 4, 56, 5, 34, 2, 5, 65]
Enter the element to search : 5
Count of 5 in list is :  3

"""