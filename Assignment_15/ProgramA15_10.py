# Write a lambda function using filter() which accepts list of numbers and return the count of even numbers
# Function Name : CountEven
# Input : List of Integer
# Output : Count of even integers
# Description : Lambda function using filter() which accepts list of numbers and return the count of even numbers

CountEven = lambda Value : ((Value % 2)==0)

def main():
    Data = []
    Size = int(input("Enter the size of element in list: "))

    print("Enter the element in list : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Elements in list are : ", Data)

    FData = list(filter(CountEven, Data))

    print("Count of even elements are : ", len(FData))

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_10.py
Enter the size of element in list: 5
Enter the element in list : 
1
2
3
4
5
Elements in list are :  [1, 2, 3, 4, 5]
Count of even elements are :  2

python ProgramA15_10.py
Enter the size of element in list: 10
Enter the element in list : 
1
2
3
4
5
6
7
8
9
10
Elements in list are :  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Count of even elements are :  5

"""