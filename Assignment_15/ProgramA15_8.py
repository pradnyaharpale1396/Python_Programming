# Write a lambda function using filter() which accepts list of numbers and return list of numbers divisible by both 3 and 5
# Function Name : Divisibleby3And5
# Input : List of Integer
# Output : List of integer divisible by 3 and 5
# Description : Lambda function using filter() which accepts list of numbers and return list of numbers divisible by both 3 and 5

Divisibleby3And5 = lambda Value : ((((Value % 3) == 0) and ((Value % 5) == 0)))

def main():
    Data = []
    Size = int(input("Enter the size of element in list: "))

    print("Enter the element in list : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Elements in list are : ", Data)

    FData = list(filter(Divisibleby3And5, Data))

    print("Number divisible by 3 & 5 are : ", FData)

if __name__ == "__main__":
    main()

"""
Output : 

python ProgramA15_8.py 
Enter the size of element in list: 4
Enter the element in list : 
55
33
37
82
Elements in list are :  [55, 33, 37, 82]
Number divisible by 3 & 5 are :  []

python ProgramA15_8.py
Enter the size of element in list: 6
Enter the element in list : 
5
15
9
8
4
45
Elements in list are :  [5, 15, 9, 8, 4, 45]
Number divisible by 3 & 5 are :  [15, 45]

"""