"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 3 **********************************

Problem statement: 
Take a string input as password. Check for the following conditions using loop and conditional:

1. Must be at least 8 characters.
2. Must contain at least 1 uppercase letter.
3. Must contain at least 1 digit.
4. Must contain at least 1 special character (@, #, $, %, etc.)

use only loop and conditional statements, and string and it's methods.

sample input:
Enter a password: Abcdef1@
Enter a password: abcdefgh

sample output:
Valid Password
Invalid Password
"""
password = input("Enter a password: ")

has_length = False
has_upper = False
has_digit = False
has_special = False

special = "@#$%&*!^"

if len(password) >= 8:
    has_length = True
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    elif ch in special:
        has_special = True

if (has_length and has_upper and has_digit and has_special) == True:
    print("Valid password")

else:
    print("Invalid password")