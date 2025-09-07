"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 3 **********************************

Problem statement: 
Take an integer input. Check whether the number is prime or not.
Print "Prime" or "Not Prime".

sample input:
Enter an integer: 7
Enter an integer: 10

sample output:
Prime
Not Prime
"""
num = int(input("Enter a number: "))

flag = 0

for i in range(2, num // 2, 1):
    if(num % i == 0):
        flag += 1

if(flag == 0):
    print(f"{num} is a prime number")

else:
    print(f"{num} is not a prime number")
