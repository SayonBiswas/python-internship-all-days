"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 6 **********************************

Problem statement:
Given a list of integers and a target sum, check if any two distinct elements sum up to the target.

sample input:
[2, 4, 5, 7, 11]

sample output:
9

"""
li = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the number: "))
    li.append(num)

print(li)

targeted_sum = int(input("Enter the targeted sum: "))

for i in range(n):
    k = li[0]
    for j in range(0, n):
        if (k + li[j]) == targeted_sum:
            num1 = k
            num2 = li[j]

print(f"[{num1}, {num2}]")
