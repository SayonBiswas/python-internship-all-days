"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 3 **********************************

Problem statement: 
write a function that takes a number as input and checks the number of prime numbers less than or equal to that number.

sample input:
Enter an integer: 120
Enter an integer: 500

sample output:
30
78
"""
def count_prime(n):
    count = 0
    for i in range(2, n + 1):
        if_prime = True
        for j in range(2, i):
            if i % j == 0:
                if_prime = False
                break
        if if_prime:
            count += 1
    return count

no = int(input("Enter the number: "))
res = count_prime(no)
print(f"Number of prime numbers present is {res}")
