"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 4 **********************************

Problem statement: 
Take a list of integers as input. Using a loop, find and print the maximum element (don’t use max() function).


sample input:
5
10
15
20
25
30

sample output:
30
"""
li = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the element: "))
    li.append(num)

print(li)
print("\n")

max_num = 0
for i in li:
    if i > max_num:
        max_num = i

print(f"Maximum number is {max_num}")
