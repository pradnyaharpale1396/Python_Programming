# WAP which accepts one character and check whether it is vowel or consonant
# Function Name : ChkVowel
# Input : a
# Output : Vowel
# Description : Accept one character and check whether it is vowel or consonant

def ChkVowel(Ch):
    if(Ch in "aeiouAEIOU"):
        return True
    else:
        return False

def main():
    Value = input("Enter character : ")

    Result = ChkVowel(Value)

    if(Result == True):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()

"""
Output :

python ProgramA12_1.py
Enter character : a
Vowel

python ProgramA12_1.py
Enter character : h
Consonant

python ProgramA12_1.py
Enter character : u
Vowel


"""