"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 6 **********************************

Problem statement:
Given two sets, find elements that are present in either set but not in both.

sample input:
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

sample output:
(1, 2, 5, 6)

"""
set1 = set()
set2 = set()

n1 = int(input("Enter the number of elements of first set: "))

for i in range(n1):
    num = int(input("Enter the number: "))
    set1.add(num)

print(set1)

n2 = int(input("Enter the number of elements of second set: "))

for j in range(n2):
    num = int(input("Enter the number: "))
    set2.add(num)

result = set1 ^ set2

print(f"Elements that are present in either set but not in both: {result}")
