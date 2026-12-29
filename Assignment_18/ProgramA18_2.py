# Write a python program which accepts N numbers from user and store it into list.Return maximum number from that list.
# Function Name : ListMaxmimum()
# Input : 13   5   45  7   4   56   34
# Output : 56
# Description :  Program which accepts N numbers from user and store it into list.Return maximum number from that list.

from functools import reduce

def ListMaxmimum(No1, No2):
    if(No1 > No2):
        return No1
    elif(No2 > No1):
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

    RData = reduce(ListMaxmimum, Data)

    print("Maximum number from list of elements is : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA18_2.py
Enter the size of elements in list: 5
Enter the elements : 
23
43
55
45 
65
Elements in list are :  [23, 43, 55, 45, 65]
Maximum number from list of elements is :  65

python ProgramA18_2.py
Enter the size of elements in list: 8
Enter the elements : 
438
238
232 
867 
435
831
843  
789
Elements in list are :  [438, 238, 232, 867, 435, 831, 843, 789]
Maximum number from list of elements is :  867

"""