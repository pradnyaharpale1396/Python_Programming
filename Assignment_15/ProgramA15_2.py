# Write a lambda function using filter() which accepts list of numbers and return true list of even number
# Function Name : CheckEven
# Input : List of integers
# Output : List of even integers
# Description : Lambda function using filter() which accepts list of numbers and return true list of even number

CheckEven = lambda Value : True if ((Value % 2) == 0) else False

def main():
    Data = []
    Size = int(input("Enter the size of elements in list : "))

    print("Enter the elements of list : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("List of elements are : ",Data)

    FData = list(filter(CheckEven, Data))

    print("List of even elements after filter() are : ", FData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_2.py
Enter the size of elements in list : 6
Enter the elements of list : 
23
11
44
28
88
94
List of elements are :  [23, 11, 44, 28, 88, 94]
List of even elements after filter() are :  [44, 28, 88, 94]

python ProgramA15_2.py
Enter the size of elements in list : 5
Enter the elements of list : 
11
21
51
101
121
List of elements are :  [11, 21, 51, 101, 121]
List of even elements after filter() are :  []

python ProgramA15_2.py
Enter the size of elements in list : 4
Enter the elements of list : 
24
17
19
48
List of elements are :  [24, 17, 19, 48]
List of even elements after filter() are :  [24, 48]

"""