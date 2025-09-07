"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 11 **********************************

Problem statement:
Write a function to find the Greatest Common Divisor (GCD) of two positive integers.

Note: The GCD of two numbers is the largest number that divides both of them without leaving a remainder.


sample input:
n1 = 24
n2 = 36

sample output:
output: 12

"""

def gcd_of_two_numbers(no1, no2):
    result = 1
    
    for i in range(1, min(no1, no2) + 1):
        if no1 % i == 0 and no2 % i == 0:
            result = i
    
    return result

num1 = int(input("Enter a positive integer: "))
num2 = int(input("Enter another positive number: "))

print(gcd_of_two_numbers(num1, num2))
