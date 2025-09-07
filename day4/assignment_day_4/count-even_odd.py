"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 4 **********************************

Problem statement: 
Given a list of integers, count how many even and odd numbers are there.
Print the count of even and odd numbers.


sample input:
5
10
15
20
30
10


sample output:
Number of even numbers: 4
Number of odd numbers: 2
"""
li = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the element: "))
    li.append(num)

print(li)
print("\n")

even_count = 0
odd_count = 0

for i in li:
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Number of even numbers: {even_count}")
print(f"Number of odd numbers: {odd_count}")
print("\n")
