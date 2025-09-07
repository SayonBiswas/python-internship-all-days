"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 6 **********************************

Problem statement:
Given two lists (not set) of integers, print the common elements.

sample input:
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

sample output:
[3, 4]

"""
li1 = []
li2 = []
li3 = []

n1 = int(input("Enter the number of elements of first list: "))

for i in range(n1):
    num1 = int(input("Enter the number: "))
    li1.append(num1)

print(li1)

n2 = int(input("Enter the number of elements of second list: "))

for j in range(n2):
    num2 = int(input("Enter the number: "))
    li2.append(num2)

print(li2)

for i in li1:
    for j in li2:
        if(i == j):
            li3.append(i)

print(f"Common elements are {li3}")
