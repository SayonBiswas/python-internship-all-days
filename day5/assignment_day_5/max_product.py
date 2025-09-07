"""
************************* Python internship 2025 *****************************
************************* Assignment Day- x **********************************

Problem statement: 
Take a list of integers. Find and print the maximum product that can be formed by multiplying any two different elements.


sample input:
Enter the number of element in the list (n): 5
3
5 
-2 
9 
-10

sample output:
90

"""
li = []
n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the number: "))
    li.append(num)

print(li)

max_prod = li[0] * li[1]

for i in range(n):
    for j in range(i + 1, n):
        prod= li[i] * li[j]
        if prod > max_prod:
            max_prod = prod

print(f"Maximum value: {max_prod}")
