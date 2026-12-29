# Write a python program which accepts N numbers from user and store it into list. Return addiiton of all prime numbers from that list.
# Main python file accepts N number from user & pass each numberto ChkPrime() function which is part of our user defined module named as MarvellousNum. 
# Name of the function from main pyhton file should be ListPrime()
# Function Name : ChkPrime & ListPrime()
# Input : 11
# Input Element: 13 5   45  7   4   56  10  34  2   5   8
# Output : 32 (13+5+7+2+5)
# Description :  Program which accepts N numbers from user and store it into list. Accept one another number from user and return frequency of that number from list

from MarvellousNum import *

def ListPrime(Data):
    Sum = 0
    PrimeList = []

    for i in Data:
        if(ChkPrime(i) == True):
            PrimeList.append(i)
            Sum = Sum + i

    print("Prime numbers in list are : ", PrimeList)
    
    return Sum
    
def main():
    Data = []
    Size = int(input("Enter the size of elements in list: "))

    print("Enter the elements : ")

    for i in range(Size):
       No = int(input())
       Data.append(No)
    
    print("Elements in list are : ", Data)

    RData = ListPrime(Data)

    print("Sum of prime number is : ", RData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA18_5.py

Enter the size of elements in list: 11
Enter the elements : 
13
5
45
7
4
56
10
34
2
5
8

Elements in list are :  [13, 5, 45, 7, 4, 56, 10, 34, 2, 5, 8]
Prime numbers in list are :  [13, 5, 7, 2, 5]
Sum of prime number is :  32


python ProgramA18_5.py

Enter the size of elements in list: 4
Enter the elements : 
13  
23
34
12

Elements in list are :  [13, 23, 34, 12]
Prime numbers in list are :  [13, 23]
Sum of prime number is :  36

"""