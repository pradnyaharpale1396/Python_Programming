# Write a lambda function using map() which accepts list of numbers and return list of square of each number
# Function Name : Square
# Input : List of integers
# Output : List of integer with square
# Description : Lambda function using map() which accepts list of numbers and return list of square of each number

Square = lambda No : (No * No)

def main():
    Data= []
    size = int(input("Enter the number of elements : "))

    print("Enter the list elements  : ")

    for i in range(size):
        No = int(input())
        Data.append(No)

    MData = list(map(Square, Data))

    print("List of elements are : ", Data)

    print("Square of numbers after map() : ", MData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_1.py
Enter the number of elements : 4
Enter the list elements  : 
2
3
4
5
List of elements are :  [2, 3, 4, 5]
Square of numbers after map() :  [4, 9, 16, 25]

"""