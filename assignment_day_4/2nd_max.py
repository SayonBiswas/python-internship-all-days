"""
************************* Python internship 2025 *****************************
************************* Assignment Day- 4 **********************************

Problem statement: 
Take a list of integers as input. Create a new list that contains only unique elements (preserving original order).
Use loops and conditionals only — don’t use set().


sample input:
5
10
10
15
25
20
30
10


sample output:
Second maximum number is: 25


"""
li = []
unique_list = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter the element: "))
    li.append(num)

print(li)
print("\n")

for i in li:
    if i not in unique_list:
        unique_list.append(i)

print(unique_list)
print("\n")

max_num = 0
sec_max = 0
for i in range(n):
    if li[i] > max_num:
        sec_max = max_num
        max_num = li[i]

print(f"Second maximum number is: {sec_max}\n")
