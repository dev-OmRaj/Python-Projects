# Imports
import math as m

'''Defining my own Exception'''
class NegativeNumError(Exception):
    pass

''' Function to Check if the input is Valid'''
def num_validator():
    while True:
        try:
            num = int(input("Enter a Number: "))
            # Creating my custom Exception class
            if num < 0:
                raise NegativeNumError(f"Negative number entered...\nEnter a postive number.")
            
        # ValueError here is wrong type 
        except ValueError:
            print(f"Invalid Input..\nEnter a Vaild number.")

        # Except my custom error
        except NegativeNumError as e:
            print(e)

        # If no error break the input loop
        else:
            return num

def prime(n):
    if n < 2:
        print(f"{n} is NOT a Prime Number.")
        return
    
    for i in range(2, m.isqrt(n)+1):
        if n % i == 0:
            print(f"{n} is NOT a Prime Number.")
            return 
        
    print(f"RESULT: {n} is a PRIME NUMBER.")


def palindrome(n):
    n_rev = int(str(n)[::-1])
    if n_rev == n:
        print(f"{n} is a PALINDROMIC NUMBER.")
    else:
        print(f"{n} is NOT a Palindromic Number.")


def armstrong(n):
    if n == 0:
        print(f"{n} is a ARMSTRONG NUMBER.")
        return
    
    x  = n
    digits = len(str(n))
    new_n = 0
    for i in range(digits):
        new_n += pow(x%10, digits)
        x = x // 10
    if new_n == n:
        print(f"{n} is a ARMSTRONG NUMBER.")
    else:
        print(f"{n} is NOT a Armstrong Number.")


def perfect(n):
    if n == 1:
        print(f"{n} is NOT a Perfect Number.")
        return
    
    sum = 1 
    for i in range(2, m.isqrt(n) + 1):
        if n % i == 0:
            sum += i
            if i*i != n:
                sum += n//i
    if n == sum:
        print(f"{n} is a PERFECT NUMBER.")
    else:
        print(f"{n} is NOT a Perfect Number.")


def check_all(n):
    prime(n)
    palindrome(n)
    armstrong(n)
    perfect(n)
    
def main():
    print("-------- Welcome to Number property descriptor--------\n")
    while(True):
        # Input Validation
        num = num_validator()
        while(True):
            print("Choose any 1 of the option given below:\n1) Check Prime\n2) Check Palindrome\n3) Check Armstrong\n4) Check perfect number\n5) Check All Property\n6) Exit")
            option = input("\nEnter you Choice: ")
            if option == '1':
                print("RESULT")
                prime(num)
                break
            elif option == '2':
                print("RESULT")
                palindrome(num)
                break
            elif option == '3':
                print("RESULT")
                armstrong(num)
                break
            elif option == '4':
                print("RESULT")
                perfect(num)
                break
            elif option == '5':
                print("RESULTS")
                check_all(num)
                break
            elif option == '6':
                exit()
            else:
                print("Wrong input!! Enter Again...")


if __name__ == "__main__":
    main()
