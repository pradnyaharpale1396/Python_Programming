# Write a lambda function using filter() which accepts list of numbers and return true list of odd number
# Function Name : CheckOdd
# Input : List of integers
# Output : List of odd integers
# Description : Lambda function using filter() which accepts list of numbers and return true list of odd number

CheckOdd = lambda Value : True if ((Value % 2) != 0) else False

def main():
    Data = []
    Size = int(input("Enter the size of elements in list : "))

    print("Enter the elements of list : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("List of elements are : ",Data)

    FData = list(filter(CheckOdd, Data))

    print("List of odd elements after filter() are : ", FData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_3.py
 
Enter the size of elements in list : 5
Enter the elements of list : 
10
25
89
46
48
List of elements are :  [10, 25, 89, 46, 48]
List of odd elements after filter() are :  [25, 89]


python ProgramA15_3.py
 
Enter the size of elements in list : 5
Enter the elements of list : 
10
25
89
46
48
List of elements are :  [10, 25, 89, 46, 48]
List of odd elements after filter() are :  [25, 89]

python ProgramA15_3.py 
Enter the size of elements in list : 6
Enter the elements of list : 
11
21
51
101
111
121
List of elements are :  [11, 21, 51, 101, 111, 121]
List of odd elements after filter() are :  [11, 21, 51, 101, 111, 121]

python ProgramA15_3.py 
Enter the size of elements in list : 4
Enter the elements of list : 
23
95
35
54
List of elements are :  [23, 95, 35, 54]
List of odd elements after filter() are :  [23, 95, 35]


"""