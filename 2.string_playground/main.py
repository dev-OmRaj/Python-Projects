import string 

class NegativeInput(Exception):
    pass

def reverse(s):
    rev_s = s[::-1]
    print(f"The reverse string of {s} is {rev_s}")

def rotate(s):
    print("Enter the step by which you want to rotate the string")
    # Asking for a number by which we will rotate the array
    k = 4
    while True:
        try:
            k = int(input("Enter: "))
        except ValueError:
            print("Enter Valid Interger!!")
        else:
            break
    
    while True:
        try:
            Type = int(input("Give Rotation Type\n1) Left Rotate\n2) Right Rotate\nEnter: "))
            if (Type < 0):
                raise NegativeInput
            elif (Type > 2):
                raise ValueError("Invalid Choice\n")
        except ValueError:
            print("Only Integers are allowed.\nEnter the choice: '1' or '2'!!\n")
        except NegativeInput:
            print("Cannot provide negative numbers as input here...\n")
        else:
            break
    
    l = len(s)
    rev = False
    if k < 0:
        rev = True
        k *= -1
    
    if k >= len(s):
        k = k % len(s)
    # Left Rotate
    if Type == 1:
        if not rev :
            rev_string = s[k:] + s[:k]
        else:
            rev_string = s[-k:] + s[:-k]
    # Right Rotated
    else:
        if not rev:
            rev_string = s[-k:] + s[:-k]
        else:
            rev_string = s[k:] + s[:k]

    print(f"The {'Left Rotated' if Type == 1 else 'Right Rotated'} version of {s} in {k if rev == False else (k * -1)} steps is: {rev_string}")
        
def vowel_consonant_count(s):
    s = s.strip().strip(string.punctuation).lower()
    vowel = {'a':0, 'e':0, 'i':0, 'o':0, 'u':0}
    vowel_count = 0
    con_count = 0
    consonant = {}
    for char in s:
        if char in vowel:
            vowel[char] += 1
            vowel_count += 1
        elif char in consonant:
            consonant[char] += 1
        else:
            if char >= 'a' and char <= 'z':
                consonant[char] = 1
                con_count += 1

    
    print(f"There are {vowel_count} no. of total Vowels and {con_count} Consonant in the given string.")
    print("Vowels List:\n")
    for key,value in vowel.items():
        print(f"'{key}':{value}")
    
    print("Consonants list:\n")
    for key in consonant:
        print(f"'{key}': {consonant[key]}")

def remove_duplicate(s):
    new_string = "".join(dict.fromkeys(s))
    print("The new string with no duplicate is: ", new_string)

def perform_all_operation(s):
    reverse(s)
    rotate(s)
    vowel_consonant_count(s)
    remove_duplicate(s)



def main():
    print("----------- Welcome to String PLayground ----------\n")
    while True:
        # string cannot be empty - input constraint
        s = input("Enter the String to have fun: ")

        print("Enter the operation which you want to perfrom:\n1) Reverse the string\n2) Rotate the string\n3) Count vowels\n4) Remove duplicate characters\n5) Perform all operations\n6) Enter a new String\n7) Exit the playground ")
        # Validating Correct Input
        while True:
            choice = input("\nEnter your Choice: ")
            if choice >= '1' and choice <= '7':
                break
            else:
                print("Wrong Input!!\n Try Again..." )

        # Performing Operation
        while True:
            if choice == '1':
                reverse(s)
                break
            elif choice == '2':
                rotate(s)
                break
            elif choice == '3':
                vowel_consonant_count(s)
                break
            elif choice == '4':
                remove_duplicate(s)
                break
            elif choice == '5':
                perform_all_operation(s)
                break
            elif choice == '6':
                break
            else:
                print("Okay Exiting the playground...\n")
                exit()
        
if __name__ == "__main__":
    main()