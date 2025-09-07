"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 6 **********************************

Problem statement:
Given a tuple of integers, convert it to a tuple without duplicates (preserve order).


sample input:
(1, 2, 2, 3, 4, 4, 5)

sample output:
(1, 2, 3, 4, 5)

"""
li = []
unique_list = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the element: "))
    li.append(num)

original_tuple = tuple(li)
print(original_tuple)

for i in li:
    if i not in unique_list:
        unique_list.append(i)

unique_tuple = tuple(unique_list)
print(unique_tuple)
